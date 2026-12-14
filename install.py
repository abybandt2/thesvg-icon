#!/usr/bin/env python3
"""Install the theSVG skill into Codex, Claude Code, or a generic agent directory."""

from __future__ import annotations

import argparse
import shutil
import sys
from pathlib import Path


SKILL_NAME = "thesvg-icons"
TARGET_DIRS = {
    "codex": Path(".codex") / "skills",
    "claude": Path(".claude") / "skills",
    "agents": Path(".agents") / "skills",
}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--target",
        choices=("codex", "claude", "agents", "all"),
        required=True,
        help="Runtime to install for.",
    )
    parser.add_argument(
        "--root",
        type=Path,
        default=Path.home(),
        help="Home or project root. Defaults to the current user's home directory.",
    )
    parser.add_argument(
        "--force",
        action="store_true",
        help="Update files in an existing installation.",
    )
    return parser.parse_args()


def install_one(source_root: Path, root: Path, target: str, force: bool) -> Path:
    destination = root.expanduser().resolve() / TARGET_DIRS[target] / SKILL_NAME
    if destination.exists() and not force:
        raise RuntimeError(
            f"{destination} already exists; use --force to update the managed files"
        )

    destination.mkdir(parents=True, exist_ok=True)
    files = [Path("SKILL.md")]
    if target == "codex":
        files.append(Path("agents/openai.yaml"))

    for relative_path in files:
        source = source_root / relative_path
        target_path = destination / relative_path
        target_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, target_path)

    return destination


def main() -> int:
    args = parse_args()
    source_root = Path(__file__).resolve().parent
    targets = tuple(TARGET_DIRS) if args.target == "all" else (args.target,)

    try:
        for target in targets:
            destination = install_one(source_root, args.root, target, args.force)
            print(f"Installed {SKILL_NAME} for {target}: {destination}")
    except (OSError, RuntimeError) as error:
        print(f"Installation failed: {error}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
