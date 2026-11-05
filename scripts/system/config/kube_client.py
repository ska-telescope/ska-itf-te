"""Thin wrapper centralising every call made to the Kubernetes API."""

from __future__ import annotations

from typing import Any

from kubernetes import client, config

HELMRELEASE_GROUP = "helm.toolkit.fluxcd.io"
HELMRELEASE_PLURAL = "helmreleases"


class KubeClient:
    """Single entry point for all Kubernetes API interactions with one cluster."""

    def __init__(
        self,
        kubeconfig: str | None = None,
        context: str | None = None,
        helmrelease_api_version: str = "v2",
    ) -> None:
        """Connect to the cluster identified by a kubeconfig context.

        :param kubeconfig: kubeconfig path (default: ``$KUBECONFIG`` / ``~/.kube/config``)
        :param context: kubeconfig context (default: current context)
        :param helmrelease_api_version: Flux HelmRelease CRD version
        """
        api_client = config.new_client_from_config(
            config_file=kubeconfig, context=context, persist_config=False
        )
        self._custom = client.CustomObjectsApi(api_client)
        self._hr_version = helmrelease_api_version

    def get_helmrelease(self, name: str, namespace: str) -> dict[str, Any]:
        """Fetch a Flux HelmRelease custom resource.

        :param name: HelmRelease name
        :param namespace: namespace containing the HelmRelease
        :return: the HelmRelease object as a dict
        """
        return self._custom.get_namespaced_custom_object(
            HELMRELEASE_GROUP, self._hr_version, namespace, HELMRELEASE_PLURAL, name
        )
