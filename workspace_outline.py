"""Print a bounded, reviewable outline of a workspace."""
import argparse
import os
from pathlib import Path

SKIP = {".git", ".venv", "node_modules", "__pycache__", ".env"}


def outline(root, depth, limit):
    pending = [(root, 0)]
    rows = []
    while pending and len(rows) < limit:
        path, level = pending.pop()
        linked = path.is_symlink() or getattr(os.path, "isjunction", lambda _: False)(path)
        directory = not linked and path.is_dir()
        if level:
            suffix = " [link]" if linked else "/" if directory else ""
            rows.append("  " * (level - 1) + path.name + suffix)
        if directory and level < depth:
            children = sorted(
                (child for child in path.iterdir()
                 if child.name not in SKIP and not child.name.startswith(".env.")),
                key=lambda child: (child.name.casefold(), child.name),
                reverse=True,
            )
            pending.extend((child, level + 1) for child in children)
    if pending:
        rows.append("... (entry limit reached)")
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", nargs="?", type=Path, default=Path.cwd())
    parser.add_argument("--depth", type=int, default=3)
    parser.add_argument("--limit", type=int, default=100)
    args = parser.parse_args()
    if args.depth < 1 or args.limit < 1:
        parser.error("depth and limit must be positive")
    try:
        if not args.folder.is_dir():
            parser.error("folder must be an existing directory")
        print("\n".join(outline(args.folder, args.depth, args.limit)))
    except OSError as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
