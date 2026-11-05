"""Write deployed versions and Helm values for the HelmReleases in config.yaml.

Writes ``versions.<format>`` (all HelmReleases) and one
``<helmrelease>_values.<format>`` per HelmRelease to the output directory.

Example::

    python software_config_extractor.py --output-dir reports/
    python software_config_extractor.py --versions-only
    python software_config_extractor.py --values-only -r ska001-dish
"""

from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path
from typing import Any

import yaml
from helm_client import HelmClient
from helmrelease_reader import HelmReleaseReader
from kube_client import KubeClient

DEFAULT_CONFIG = Path(__file__).with_name("config.yaml")


def load_config(path: Path) -> dict[str, Any]:
    """Load and validate the extractor configuration.

    :param path: path to the YAML config file
    :return: parsed configuration
    :raises ValueError: if the configuration is incomplete or malformed
    """
    with path.open(encoding="utf-8") as handle:
        cfg = yaml.safe_load(handle) or {}
    if not (cfg.get("flux-resources") or {}).get("namespace"):
        raise ValueError(f"{path}: 'flux-resources.namespace' is required")
    if not isinstance(cfg.get("helmreleases") or [], list):
        raise ValueError(f"{path}: 'helmreleases' must be a list of names")
    if not isinstance(cfg.get("cluster_contexts") or {}, dict):
        raise ValueError(f"{path}: 'cluster_contexts' must map secret names to contexts")
    return cfg


def write_report(path: Path, data: Any, fmt: str) -> None:
    """Write ``data`` to ``path`` as YAML or JSON.

    :param path: output file
    :param data: data to serialise
    :param fmt: ``yaml`` or ``json``
    """
    if fmt == "json":
        text = json.dumps(data, indent=2) + "\n"
    else:
        text = yaml.safe_dump(data, sort_keys=False)
    path.write_text(text, encoding="utf-8")
    print(f"Wrote {path}")


def main(argv: list[str] | None = None) -> int:
    """Entry point.

    :param argv: command-line arguments (default: ``sys.argv[1:]``)
    :return: process exit code (1 if any HelmRelease could not be fully read)
    """
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("-c", "--config", type=Path, default=DEFAULT_CONFIG)
    parser.add_argument(
        "-o",
        "--output-dir",
        type=Path,
        default=Path(),
        help="directory for versions.<format> and <helmrelease>_values.<format> files "
        "(default: current directory)",
    )
    parser.add_argument("-f", "--format", choices=("yaml", "json"), default="yaml")
    parser.add_argument(
        "-r",
        "--helmrelease",
        action="append",
        metavar="NAME",
        help="HelmRelease to extract (repeatable); overrides 'helmreleases' in the config",
    )
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument(
        "--versions-only",
        action="store_true",
        help="write versions only (from the HelmReleases); skip Helm values retrieval",
    )
    mode.add_argument(
        "--values-only", action="store_true", help="write values only; skip versions"
    )
    args = parser.parse_args(argv)
    logging.basicConfig(format="%(levelname)s: %(message)s")

    cfg = load_config(args.config)
    names = args.helmrelease or cfg.get("helmreleases")
    if not names:
        parser.error("no HelmReleases given: use --helmrelease or 'helmreleases' in the config")
    flux = cfg["flux-resources"]
    kube_client = KubeClient(
        kubeconfig=cfg.get("kubeconfig"),
        context=flux.get("context"),
        helmrelease_api_version=flux.get("helmrelease_api_version", "v2"),
    )
    reader = HelmReleaseReader(
        kube_client,
        HelmClient(kubeconfig=cfg.get("kubeconfig")),
        flux_context=flux.get("context"),
        flux_namespace=flux["namespace"],
        cluster_contexts=cfg.get("cluster_contexts"),
    )
    want_versions, want_values = not args.values_only, not args.versions_only
    releases = reader.read_all(names, versions=want_versions, values=want_values)

    args.output_dir.mkdir(parents=True, exist_ok=True)
    if want_versions:
        versions = {"helmreleases": [r.version_dict() for r in releases]}
        write_report(args.output_dir / f"versions.{args.format}", versions, args.format)
    if want_values:
        # Releases that failed have no values; their errors are logged below.
        for r in releases:
            if r.values is not None:
                path = args.output_dir / f"{r.name}_values.{args.format}"
                write_report(path, r.values, args.format)

    errors = [r for r in releases if r.error]
    for r in errors:
        logging.error("%s: %s", r.name, r.error)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
