"""Fetch third-party corpora into ``data/external`` reproducibly.

Usage::

    uv run python scripts/fetch_external_data.py --config configs/default.yaml
    uv run python scripts/fetch_external_data.py --dataset moral_stories --dry-run

This scaffold keeps a single in-code dataset registry, clones each dataset into
``data/external/<dataset_id>/``, and writes a machine-readable fetch manifest
for provenance tracking.
"""

from __future__ import annotations

import argparse
import json
import shutil
import subprocess
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import yaml

from story2belief.utils.logging import get_logger

logger = get_logger(__name__)


@dataclass(frozen=True, slots=True)
class DatasetSpec:
    """Metadata for one external dataset source.

    Parameters
    ----------
    dataset_id:
        Local identifier used as destination directory name.
    repo_url:
        Upstream git repository URL.
    pinned_rev:
        Optional commit/tag to checkout after clone. When ``None``,
        the repository default branch tip is used.
    description:
        Human-readable dataset note for the manifest.
    """

    dataset_id: str
    repo_url: str
    pinned_rev: str | None
    description: str


DATASET_REGISTRY: tuple[DatasetSpec, ...] = (
    DatasetSpec(
        dataset_id="moralstory",
        repo_url="https://github.com/thu-coai/MoralStory.git",
        pinned_rev="fb6f2f89b464c9dbb70f614b16512c2ea0cb8e86",
        description="MoralStory / STORAL corpus and code.",
    ),
    DatasetSpec(
        dataset_id="moral_stories",
        repo_url="https://github.com/demelin/moral_stories.git",
        pinned_rev="76ec822f267a621eb7e7420e78c8199ada8df5bc",
        description="Moral Stories corpus with norms/intents/actions/outcomes.",
    ),
    DatasetSpec(
        dataset_id="llm_story_morals",
        repo_url="https://github.com/davidghobson1/llm-story-morals.git",
        pinned_rev="d05e6618408fe83b7b164b21bcd56a1415717bc7",
        description="Prompts and codebooks for story-moral extraction.",
    ),
)


def _run_git(command: list[str], cwd: Path | None, dry_run: bool) -> str:
    """Run one git command and return stdout.

    Parameters
    ----------
    command:
        Full command argv list.
    cwd:
        Working directory for subprocess execution.
    dry_run:
        If ``True``, only log the command and skip execution.

    Returns
    -------
    str
        Command stdout (trimmed). Empty when ``dry_run`` is enabled.
    """

    location = cwd if cwd is not None else Path.cwd()
    logger.info("git command cwd=%s cmd=%s", location, " ".join(command))
    if dry_run:
        return ""

    completed = subprocess.run(
        command,
        cwd=cwd,
        check=True,
        text=True,
        capture_output=True,
    )
    return completed.stdout.strip()


def _resolve_external_dir(config_path: Path, output_dir: Path | None) -> Path:
    """Resolve the destination path for external datasets."""

    if output_dir is not None:
        return output_dir

    with config_path.open("r", encoding="utf-8") as handle:
        config = yaml.safe_load(handle) or {}
    paths = config.get("paths", {})
    external = paths.get("external", "data/external")
    return Path(external)


def _selected_specs(dataset_ids: list[str]) -> list[DatasetSpec]:
    """Return selected dataset specs from the registry."""

    by_id = {spec.dataset_id: spec for spec in DATASET_REGISTRY}
    if not dataset_ids or "all" in dataset_ids:
        return list(DATASET_REGISTRY)
    return [by_id[item] for item in dataset_ids]


def _sync_dataset(
    spec: DatasetSpec,
    destination: Path,
    *,
    dry_run: bool,
    force: bool,
    update: bool,
    depth: int,
) -> dict[str, Any]:
    """Clone or update one dataset repository."""

    status = "skipped"
    destination_exists = destination.exists()
    git_dir = destination / ".git"

    if destination_exists and force:
        logger.warning("Removing existing dataset directory: %s", destination)
        if not dry_run:
            shutil.rmtree(destination)
        destination_exists = False

    if not destination_exists:
        clone_cmd = [
            "git",
            "clone",
            "--depth",
            str(depth),
            spec.repo_url,
            str(destination),
        ]
        _run_git(clone_cmd, cwd=None, dry_run=dry_run)
        status = "cloned"
    elif git_dir.exists() and update:
        _run_git(["git", "fetch", "--tags", "--prune"], cwd=destination, dry_run=dry_run)
        _run_git(["git", "pull", "--ff-only"], cwd=destination, dry_run=dry_run)
        status = "updated"
    elif git_dir.exists():
        logger.info("Dataset already present, skipping: %s", destination)
    else:
        raise RuntimeError(f"Destination exists but is not a git repo: {destination}")

    if spec.pinned_rev is not None:
        _run_git(["git", "checkout", spec.pinned_rev], cwd=destination, dry_run=dry_run)
        status = "checked_out_pinned_rev"

    resolved_rev = ""
    if not dry_run and destination.exists():
        resolved_rev = _run_git(["git", "rev-parse", "HEAD"], cwd=destination, dry_run=False)

    entry: dict[str, Any] = asdict(spec)
    entry.update(
        {
            "destination": str(destination),
            "status": status,
            "resolved_rev": resolved_rev,
        }
    )
    return entry


def _write_manifest(output_dir: Path, entries: list[dict[str, Any]], *, dry_run: bool) -> None:
    """Write fetch manifest to the external data directory."""

    manifest = {
        "created_at": datetime.now(timezone.utc).isoformat(),
        "dataset_count": len(entries),
        "datasets": entries,
    }
    manifest_path = output_dir / "fetch_manifest.json"
    logger.info("Writing fetch manifest: %s", manifest_path)
    if dry_run:
        return
    output_dir.mkdir(parents=True, exist_ok=True)
    manifest_path.write_text(json.dumps(manifest, indent=2, ensure_ascii=True), encoding="utf-8")


def main() -> int:
    """CLI entry point."""

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, default=Path("configs/default.yaml"))
    parser.add_argument("--output-dir", type=Path, default=None)
    parser.add_argument(
        "--dataset",
        action="append",
        choices=["all", *[item.dataset_id for item in DATASET_REGISTRY]],
        default=None,
        help="Dataset id to fetch; repeat to select multiple. Default: all.",
    )
    parser.add_argument("--depth", type=int, default=1, help="Clone depth for new repositories.")
    parser.add_argument(
        "--update",
        action=argparse.BooleanOptionalAction,
        default=True,
        help="Update already-cloned repositories (default: true).",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Delete existing local dataset directories before cloning.",
    )
    parser.add_argument("--dry-run", action="store_true", help="Log actions without modifying disk.")
    args = parser.parse_args()

    external_dir = _resolve_external_dir(config_path=args.config, output_dir=args.output_dir)
    specs = _selected_specs(args.dataset or ["all"])

    logger.info("External dataset destination: %s", external_dir)
    logger.info("Datasets selected: %s", ", ".join(spec.dataset_id for spec in specs))

    entries: list[dict[str, Any]] = []
    for spec in specs:
        destination = external_dir / spec.dataset_id
        entry = _sync_dataset(
            spec,
            destination,
            dry_run=args.dry_run,
            force=args.force,
            update=args.update,
            depth=args.depth,
        )
        entries.append(entry)

    _write_manifest(external_dir, entries, dry_run=args.dry_run)
    logger.info("Completed dataset sync for %d repositories.", len(entries))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
