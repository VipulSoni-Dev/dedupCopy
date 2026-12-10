# dedupCopy

**dedupCopy** is a small Tkinter desktop app that copies files from a source
folder to a destination while skipping files with duplicate content.

## Features

- Recursively scans the source folder.
- Uses SHA-256 hashes to identify identical file contents, even when filenames
  differ.
- Checks files already in the destination so matching content is not copied
  again.
- Preserves source subfolder structure for copied files.
- Shows scan progress, copied and skipped counts, and file errors.
- Keeps the source files unchanged.

## Requirements

- Python 3.8 or newer.
- Tkinter (included with most standard Python installations; on Windows, the
  Python installation must include Tcl/Tk).

No third-party Python packages are required.

## Run on Windows

Open PowerShell in the project folder and run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python dedupCopy.py
```

If PowerShell does not recognize `python`, use the Python launcher instead:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python dedupCopy.py
```

## How to use

1. Choose a **Source folder**.
2. Choose a different **Destination folder**.
3. Click **Scan & Copy** and follow the progress and result counts.

The source and destination cannot be the same folder, or contain one another.
Files already present in the destination are included in duplicate detection;
dedupCopy does not remove duplicates that were already there. If a new,
non-duplicate source file has the same relative path as a destination file,
that destination file will be replaced.

## Sample folders

The `source/` and `destination/` folders contain sample files for trying the
app. Some files have identical contents so you can observe duplicate skipping.

## Project layout

```text
dedupCopy/
├── dedupCopy.py
├── source/          # Sample input files
├── destination/     # Sample output files
└── README.md
```
