"""Install the bundled styles for the current Matplotlib configuration."""

import argparse
import os
from pathlib import Path
import shutil


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--force", action="store_true", help="replace conflicting styles")
    args = parser.parse_args()

    # Matplotlib changes MPLCONFIGDIR if it falls back to a temporary directory.
    requested = os.environ.get("MPLCONFIGDIR")
    import matplotlib as mpl

    destination = Path(mpl.get_configdir()) / "stylelib"
    if os.environ.get("MPLCONFIGDIR") != requested:
        parser.error("Set MPLCONFIGDIR to a writable, persistent directory and retry.")

    sources = sorted(Path(__file__).resolve().with_name("styles").glob("*.mplstyle"))
    if not sources:
        parser.error("No .mplstyle files found in styles/.")

    destination.mkdir(parents=True, exist_ok=True)
    pending = []
    for source in sources:
        target = destination / source.name
        if target.is_symlink():
            parser.error(f"Refusing to overwrite symlink {target}")
        if target.exists():
            if target.read_bytes() == source.read_bytes():
                continue
            if not args.force:
                parser.error(f"{target} differs. Use --force to replace it.")
        pending.append((source, target))

    for source, target in pending:
        shutil.copyfile(source, target)
    print(f"Installed {len(pending)} of {len(sources)} styles in {destination}. "
          "Unchanged files were skipped.")


if __name__ == "__main__":
    main()
