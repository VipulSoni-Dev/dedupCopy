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

For local builds, the Windows file metadata defaults to version `0.1.0`. Set
`DEDUPCOPY_VERSION` to a `MAJOR.MINOR.PATCH` version before building to change
it.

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

## Code Signing Policy

Free code signing provided by [SignPath.io](https://about.signpath.io),
certificate by [SignPath Foundation](https://signpath.org/). SignPath
Foundation approval and account setup are pending; no binary is represented as
signed until the signing request completes.

### Project roles

- **Author and maintainer:** Vipul Soni.
- **Source review:** The project maintainer reviews source changes before
  release.
- **Signing approvers:** The authorized approver must be designated in the
  SignPath project before signing is enabled. Every release signing request
  requires manual approval.

All accounts with access to the source repository or signing project must use
multi-factor authentication.

### Build and version integrity

- Source code and build scripts are publicly maintained in the
  [dedupCopy GitHub repository](https://github.com/VipulSoni-Dev/dedupCopy).
- Only Windows binaries built from this project's source code are submitted for
  signing.
- Official Windows releases are built from version tags in the format
  `vMAJOR.MINOR.PATCH` by GitHub Actions.
- The executable metadata sets **ProductName** to `dedupCopy` and **ProductVersion**
  to the version tag.
- Before signing is enabled, the SignPath artifact configuration must enforce
  these product-name and product-version values.
- The `signed-release` GitHub environment must be configured with required
  reviewers. The SignPath signing policy must also require manual approval.
  The signing approver's identity and these approval controls must be confirmed
  before setting `SIGNPATH_READY` to `true`.

This policy applies to official Windows executable releases of dedupCopy.

### Privacy

The application processes files locally and does not transmit file contents,
filenames, or personal information. It will not transfer information to other
networked systems. Separately, after signing is configured, the project's
tag-based release workflow uploads release binaries to GitHub and submits them
to SignPath.

### Releases and signing setup

SignPath Foundation requires a public release before accepting a project for
signing. To publish an initial unsigned Windows release, choose a version and
build with matching executable metadata. For example, for version `0.1.0`,
run these commands in PowerShell:

```powershell
$env:DEDUPCOPY_VERSION = "0.1.0"
.\build.bat
git tag v0.1.0
git push origin v0.1.0
```

Then create a GitHub Release for that tag and attach `dist\dedupCopy.exe`.
Include a link to this Code Signing Policy in the release description and
clearly state that the initial binary is unsigned and SignPath approval is
pending. The signing job is skipped until the `SIGNPATH_READY` repository
variable is set to `true`.

After SignPath approval, configure the GitHub.com trusted build system, the
project, the artifact configuration, and the manually approved signing policy.
Then add these GitHub Actions settings under **Settings → Secrets and
variables → Actions**:

- Secret: `SIGNPATH_API_TOKEN` (a token with submitter permission).
- Variables: `SIGNPATH_READY` (`true` only after all signing controls are
  configured), `SIGNPATH_ORGANIZATION_ID`, `SIGNPATH_PROJECT_SLUG`,
  `SIGNPATH_ARTIFACT_CONFIGURATION_SLUG`, and `SIGNPATH_SIGNING_POLICY_SLUG`.

Configure required reviewers for the `signed-release` environment under
**Settings → Environments**. After that, pushing a valid version tag starts the
build, pauses for approval, submits the executable to SignPath, and publishes
the signed binary as a GitHub Release.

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
├── generate_version_info.py
├── assets/           # App icon assets
├── build.bat
├── build.sh
├── requirements-build.txt
├── source/          # Sample input files
├── destination/     # Sample output files
└── README.md
```
