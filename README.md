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
- Uses a custom file-and-checkmark app icon.
- Keeps the source files unchanged.

## Requirements

- Python 3.8 or newer.
- Tkinter (included with most standard Python installations; on Windows, the
  Python installation must include Tcl/Tk).

No third-party Python packages are required.

## Build a standalone Windows executable

The build requires Windows, Python with Tkinter/Tcl-Tk support, and an internet
connection for the initial PyInstaller install. From the project folder, run:

```powershell
.\build.bat
```

The script creates an isolated `.build-venv`, installs the build dependency
from `requirements-build.txt`, and creates a single-file, windowed executable
at `dist\dedupCopy.exe`. This is an executable, not an installer. Re-run the
script after changing the app.

## Build a standalone Linux executable

Run this script on Linux; PyInstaller does not cross-compile between operating
systems:

```bash
bash build.sh
```

The script creates an isolated `.build-venv-linux`, installs PyInstaller, and
builds `dist/dedupCopy`. Tkinter and Python's `venv` support must be installed
for the selected Python. On Debian or Ubuntu, install them with:

```bash
sudo apt install python3-tk python3-venv
```

Build on the Linux distribution where you plan to run the executable, since
Linux binaries may depend on system libraries. The result is a standalone
executable, not an installer.

## Free code signing for eligible open-source projects

The executable produced locally is unsigned, so Windows Smart App Control may
block it. Eligible open-source projects can apply to the
[SignPath Foundation](https://signpath.org/) for free code signing. Approval
and SignPath project setup are required before the signing workflow can run.

After setup, add these GitHub Actions settings under the repository's
**Settings → Secrets and variables → Actions**:

- Secret: `SIGNPATH_API_TOKEN`
- Variables: `SIGNPATH_ORGANIZATION_ID`, `SIGNPATH_PROJECT_SLUG`, and
  `SIGNPATH_SIGNING_POLICY_SLUG`

Then run **Build and sign Windows executable** from the repository's
**Actions** tab. The signed executable will be available as the
`dedupCopy-signed` workflow artifact. Until signing is configured, run the app
from source with `python dedupCopy.py`.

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
├── .github/workflows/sign-windows.yml
├── LICENSE
├── dedupCopy.py
├── assets/           # App icon assets
├── build.bat
├── build.sh
├── requirements-build.txt
├── source/          # Sample input files
├── destination/     # Sample output files
└── README.md
```
