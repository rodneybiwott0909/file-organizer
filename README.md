# File Organizer

A Python CLI that tidies a cluttered folder (like Downloads) by sorting files into category folders. Zero dependencies.

## Usage
```bash
python organizer.py ~/Downloads --dry-run   # preview
python organizer.py ~/Downloads             # do it
python -m unittest discover tests           # run tests
```

## Highlights
- `--dry-run` mode to preview changes safely
- Never overwrites: name clashes become `file (1).ext`
- Skips hidden files and subfolders
- Unit-tested with temp directories
