"""Create a new project from _template/ and list it in its category README.

Usage:
    python scripts/new_project.py <category> <project_name> "One-line description" [--stack "LangGraph, Claude"]
"""

import argparse
import datetime
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "_template"
MARKER = "<!-- new projects are appended below this line -->"


def categories() -> list[str]:
    return sorted(
        p.name for p in ROOT.iterdir()
        if p.is_dir() and (p / "README.md").exists()
        and not p.name.startswith((".", "_")) and p.name not in {"docs", "scripts"}
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("category", help="one of: " + ", ".join(categories()))
    parser.add_argument("name", help="folder name, e.g. pdf_chat_rag")
    parser.add_argument("description", help="one-line description")
    parser.add_argument("--stack", default="", help="comma-separated stack, shown in the index")
    args = parser.parse_args()

    if args.category not in categories():
        print(f"Unknown category '{args.category}'. Choose from: {', '.join(categories())}")
        return 1

    name = args.name.strip().lower().replace(" ", "_").replace("-", "_")
    dest = ROOT / args.category / name
    if dest.exists():
        print(f"{dest.relative_to(ROOT)} already exists")
        return 1

    title = name.replace("_", " ").title()
    shutil.copytree(TEMPLATE, dest)
    for f in list(dest.rglob("*")):
        if f.is_file():
            text = f.read_text(encoding="utf-8")
            text = (text.replace("{{PROJECT_TITLE}}", title)
                        .replace("{{PROJECT_NAME}}", name)
                        .replace("{{DESCRIPTION}}", args.description))
            f.write_text(text, encoding="utf-8")
            if "{{PROJECT_NAME}}" in f.name:
                f.rename(f.with_name(f.name.replace("{{PROJECT_NAME}}", name)))

    index = ROOT / args.category / "README.md"
    content = index.read_text(encoding="utf-8")
    row = f"| [{title}]({name}/) | {args.description} | {args.stack} | {datetime.date.today():%Y-%m-%d} |"
    if MARKER in content:
        content = content.rstrip("\n") + "\n" + row + "\n"
        index.write_text(content, encoding="utf-8")

    print(f"Created {dest.relative_to(ROOT).as_posix()}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
