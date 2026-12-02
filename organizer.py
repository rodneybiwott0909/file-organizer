#!/usr/bin/env python3
"""Organize a messy folder into subfolders by file type."""
import argparse
import shutil
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".odt"},
    "Spreadsheets": {".xls", ".xlsx", ".csv"},
    "Presentations": {".ppt", ".pptx"},
    "Archives": {".zip", ".tar", ".gz", ".rar", ".7z"},
    "Audio": {".mp3", ".wav", ".m4a"},
    "Video": {".mp4", ".mkv", ".mov", ".avi"},
    "Code": {".py", ".js", ".html", ".css", ".json", ".sh"},
}


def category_for(path: Path) -> str:
    ext = path.suffix.lower()
    for name, exts in CATEGORIES.items():
        if ext in exts:
            return name
    return "Other"


def unique_target(target: Path) -> Path:
    """Avoid overwriting: report.pdf -> report (1).pdf"""
    if not target.exists():
        return target
    n = 1
    while True:
        candidate = target.with_name(f"{target.stem} ({n}){target.suffix}")
        if not candidate.exists():
            return candidate
        n += 1


def organize(folder: Path, dry_run: bool = False) -> dict:
    """Move files into category folders. Returns {category: count}."""
    if not folder.is_dir():
        raise NotADirectoryError(f"{folder} is not a directory")
    summary = {}
    for item in sorted(folder.iterdir()):
        if not item.is_file() or item.name.startswith("."):
            continue
        category = category_for(item)
        dest_dir = folder / category
        target = unique_target(dest_dir / item.name)
        print(f"{'[dry-run] ' if dry_run else ''}{item.name} -> {category}/{target.name}")
        if not dry_run:
            dest_dir.mkdir(exist_ok=True)
            shutil.move(str(item), str(target))
        summary[category] = summary.get(category, 0) + 1
    return summary


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path, help="Folder to organize")
    parser.add_argument("--dry-run", action="store_true", help="Preview without moving files")
    args = parser.parse_args()
    summary = organize(args.folder, args.dry_run)
    total = sum(summary.values())
    print(f"\n{total} file(s) {'would be ' if args.dry_run else ''}organized: {summary}")


if __name__ == "__main__":
    main()
