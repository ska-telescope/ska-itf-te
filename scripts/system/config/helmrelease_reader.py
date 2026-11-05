"""Read deployed versions and Helm values for Flux HelmReleases.

For each HelmRelease, ``status.history`` (newest first) gives the Helm release
name and namespace, and ``spec.kubeConfig`` identifies the cluster the chart is
installed in. The installed versions and values are then pulled from that
cluster with ``helm get metadata`` and ``helm get values --all``.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

from helm_client import HelmClient
from kube_client import KubeClient
from kubernetes.client.exceptions import ApiException


@dataclass
class HelmReleaseInfo:
    """Deployed versions and values for one Flux HelmRelease."""

    name: str
    # Chart name/version and app version of the installed Helm release.
    chart: str | None = None
    chart_version: str | None = None
    app_version: str | None = None
    cluster: str | None = None
    namespace: str | None = None
    release: str | None = None
    # Output of `helm get values --all`; None when values were not requested.
    values: dict[str, Any] | None = None
    error: str | None = None

    def version_dict(self) -> dict[str, Any]:
        """Return the version fields as a plain dict (no values).

        ``error`` is omitted when not set.

        :return: dict of all fields except ``values``
        """
        result = asdict(self)
        del result["values"]
        if result["error"] is None:
            del result["error"]
        return result


class HelmReleaseReader:
    """Read deployed versions and Helm values for Flux HelmReleases."""

    def __init__(
        self,
        kube: KubeClient,
        helm: HelmClient,
        flux_context: str | None,
        flux_namespace: str,
        cluster_contexts: dict[str, str] | None = None,
    ) -> None:
        """Create a reader.

        :param kube: client for the cluster holding the HelmReleases
        :param helm: client used to query the installed Helm releases
        :param flux_context: kubeconfig context of the cluster holding the HelmReleases
            (used for releases installed into that same cluster)
        :param flux_namespace: namespace containing the HelmReleases
        :param cluster_contexts: Flux kubeConfig Secret name -> local kubeconfig context,
            for HelmReleases installing into remote clusters
        """
        self._kube = kube
        self._helm = helm
        self._flux_context = flux_context
        self._flux_namespace = flux_namespace
        self._cluster_contexts = cluster_contexts or {}

    def read(self, name: str, versions: bool = True, values: bool = True) -> HelmReleaseInfo:
        """Read the deployed versions and/or values of one HelmRelease.

        * versions and values: both pulled from the installed Helm release on the
          target cluster (``helm get metadata`` / ``helm get values --all``).
        * versions only: taken from the HelmRelease's ``status.history`` (Flux's
          record of what it installed), so only the Flux cluster is queried.
        * values only: ``helm get values --all`` only.

        Errors are recorded in ``HelmReleaseInfo.error`` rather than raised, so one
        broken release does not prevent reporting on the others.

        :param name: HelmRelease name
        :param versions: report chart/app versions
        :param values: pull the Helm values from the target cluster
        :return: deployed release information
        """
        info = HelmReleaseInfo(name=name)
        try:
            hr = self._kube.get_helmrelease(name, self._flux_namespace)
            history = hr.get("status", {}).get("history") or []
            if not history:
                info.error = "HelmRelease has no deployment history"
                return info
            latest = history[0]
            info.release = latest["name"]
            info.namespace = latest["namespace"]

            secret_ref = (hr["spec"].get("kubeConfig") or {}).get("secretRef")
            if not secret_ref:
                info.cluster = self._flux_context
            else:
                info.cluster = self._cluster_contexts.get(secret_ref["name"])

            if not values:
                info.chart = latest.get("chartName")
                info.chart_version = latest.get("chartVersion")
                info.app_version = latest.get("appVersion")
                return info

            if secret_ref and info.cluster is None:
                info.error = (
                    f"no cluster_contexts entry for kubeConfig secret {secret_ref['name']!r}"
                )
                return info

            if versions:
                metadata = self._helm.get_metadata(info.release, info.namespace, info.cluster)
                info.chart = metadata.get("chart")
                info.chart_version = metadata.get("version")
                info.app_version = metadata.get("appVersion")
            info.values = self._helm.get_values(info.release, info.namespace, info.cluster)
        except ApiException as err:
            info.error = f"{err.status} {err.reason}"
        except Exception as err:  # noqa: BLE001 - report any failure per release
            info.error = f"{type(err).__name__}: {err}"
        return info

    def read_all(
        self, names: list[str], versions: bool = True, values: bool = True
    ) -> list[HelmReleaseInfo]:
        """Read several HelmReleases.

        :param names: HelmRelease names
        :param versions: report chart/app versions
        :param values: pull the Helm values from the target clusters
        :return: one result per name, in order
        """
        return [self.read(name, versions, values) for name in names]
