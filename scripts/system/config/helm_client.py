"""Thin wrapper centralising every call made to the Helm CLI."""

from __future__ import annotations

import json
import subprocess
from typing import Any


class HelmError(RuntimeError):
    """Raised when a Helm command fails."""


class HelmClient:
    """Single entry point for all Helm CLI invocations."""

    def __init__(self, kubeconfig: str | None = None, helm_binary: str = "helm") -> None:
        """Create a client.

        :param kubeconfig: kubeconfig path passed to Helm (default: Helm's default)
        :param helm_binary: Helm executable to run
        """
        self._kubeconfig = kubeconfig
        self._helm = helm_binary

    def _run(self, *args: str, namespace: str, context: str | None) -> Any:
        """Run a Helm command with JSON output and return the parsed result.

        :param args: Helm subcommand and arguments
        :param namespace: release namespace
        :param context: kubeconfig context (None for the current context)
        :return: parsed JSON output
        :raises HelmError: if Helm exits non-zero
        """
        cmd = [self._helm, *args, "--namespace", namespace, "--output", "json"]
        if context:
            cmd += ["--kube-context", context]
        if self._kubeconfig:
            cmd += ["--kubeconfig", self._kubeconfig]
        proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
        if proc.returncode != 0:
            raise HelmError(proc.stderr.strip() or f"{' '.join(cmd)} exited {proc.returncode}")
        return json.loads(proc.stdout)

    def get_values(self, release: str, namespace: str, context: str | None) -> dict[str, Any]:
        """Return ``helm get values <release> --all``.

        :param release: Helm release name
        :param namespace: release namespace
        :param context: kubeconfig context of the cluster the release is installed in
        :return: computed values of the latest revision
        """
        return (
            self._run("get", "values", release, "--all", namespace=namespace, context=context)
            or {}
        )

    def get_metadata(self, release: str, namespace: str, context: str | None) -> dict[str, Any]:
        """Return ``helm get metadata <release>`` (chart, version, appVersion, ...).

        :param release: Helm release name
        :param namespace: release namespace
        :param context: kubeconfig context of the cluster the release is installed in
        :return: metadata of the latest revision
        """
        return self._run("get", "metadata", release, namespace=namespace, context=context)
