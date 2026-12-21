#!/usr/bin/env python3
"""Ensure bundled PostgreSQL initialization omits unused bare databases."""

from __future__ import annotations

import os
import pathlib
import re
import subprocess

import yaml

INSTALLER = pathlib.Path(__file__).resolve().parents[1]
INFRA_CHART = INSTALLER / "charts/osac-infra"


def render_infra() -> list[dict[str, object]]:
    command = [
        os.environ.get("HELM_BIN", "helm"),
        "template",
        "osac-infra",
        str(INFRA_CHART),
        "--set",
        "bundledPostgres.enabled=true",
    ]
    result = subprocess.run(command, check=False, capture_output=True, text=True)
    if result.returncode:
        raise RuntimeError(f"Helm render failed: {' '.join(command)}\n{result.stderr}")
    return [doc for doc in yaml.safe_load_all(result.stdout) if isinstance(doc, dict)]


def postgres_init_script(docs: list[dict[str, object]]) -> str:
    matches = [
        doc
        for doc in docs
        if doc.get("kind") == "Secret"
        and isinstance(doc.get("metadata"), dict)
        and doc["metadata"].get("name") == "postgres-init"
    ]
    assert len(matches) == 1, f"expected one Secret/postgres-init, found {len(matches)}"
    data = matches[0].get("stringData")
    assert isinstance(data, dict) and isinstance(data.get("init.sh"), str), (
        "expected Secret/postgres-init to contain init.sh"
    )
    return data["init.sh"]


def main() -> None:
    init_script = postgres_init_script(render_infra())
    for database in ("service", "metering"):
        assert not re.search(
            rf"(?im)^\s*create\s+database\s+{database}\b", init_script
        ), f"postgres init must not create the unused bare {database} database"
    print("Bundled PostgreSQL render checks passed.")


if __name__ == "__main__":
    main()
