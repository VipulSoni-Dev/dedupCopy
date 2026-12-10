#!/usr/bin/env bash
set -euo pipefail

PROJECT_ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
BUILD_ENV="$PROJECT_ROOT/.build-venv-linux"
BUILD_PYTHON="$BUILD_ENV/bin/python"

if ! command -v python3 >/dev/null 2>&1; then
    echo "Python 3 is required to build dedupCopy." >&2
    exit 1
fi

if [[ ! -x "$BUILD_PYTHON" ]]; then
    python3 -m venv "$BUILD_ENV"
fi

if ! "$BUILD_PYTHON" -c "import tkinter" >/dev/null 2>&1; then
    echo "Tkinter is missing. Install Tkinter and venv support for Python 3, then retry." >&2
    echo "On Debian or Ubuntu: sudo apt install python3-tk python3-venv" >&2
    exit 1
fi

"$BUILD_PYTHON" -m pip install -r "$PROJECT_ROOT/requirements-build.txt"
"$BUILD_PYTHON" -m PyInstaller \
    --noconfirm \
    --clean \
    --onefile \
    --name dedupCopy \
    --add-data "$PROJECT_ROOT/assets/dedupcopy.png:assets" \
    --distpath "$PROJECT_ROOT/dist" \
    --workpath "$PROJECT_ROOT/build/linux" \
    --specpath "$PROJECT_ROOT/build/linux" \
    "$PROJECT_ROOT/dedupCopy.py"

echo "Build complete: $PROJECT_ROOT/dist/dedupCopy"
