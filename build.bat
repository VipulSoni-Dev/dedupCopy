@echo off
setlocal
cd /d "%~dp0"

set "BUILD_ENV=%~dp0.build-venv"
set "BUILD_PYTHON=%BUILD_ENV%\Scripts\python.exe"

if not exist "%BUILD_PYTHON%" (
    where py >nul 2>&1
    if not errorlevel 1 (
        py -m venv "%BUILD_ENV%"
    ) else (
        python -m venv "%BUILD_ENV%"
    )
    if errorlevel 1 (
        echo Failed to create the build environment.
        exit /b 1
    )
)

if not defined DEDUPCOPY_VERSION set "DEDUPCOPY_VERSION=0.1.0"

"%BUILD_PYTHON%" -c "import tkinter"
if errorlevel 1 (
    echo Tkinter is missing. Install Python with Tcl/Tk support, then run this script again.
    exit /b 1
)

"%BUILD_PYTHON%" "%~dp0generate_version_info.py" "%DEDUPCOPY_VERSION%" "%~dp0build\version_info.txt"
if errorlevel 1 (
    echo Failed to generate Windows version metadata.
    exit /b 1
)

"%BUILD_PYTHON%" -m pip install -r "%~dp0requirements-build.txt"
if errorlevel 1 (
    echo Failed to install build requirements.
    exit /b 1
)

"%BUILD_PYTHON%" -m PyInstaller --noconfirm --clean --onefile --windowed --name dedupCopy --icon "%~dp0assets\dedupcopy.ico" --version-file "%~dp0build\version_info.txt" --add-data "%~dp0assets\dedupcopy.png;assets" --distpath "%~dp0dist" --workpath "%~dp0build" --specpath "%~dp0build" "%~dp0dedupCopy.py"
if errorlevel 1 (
    echo PyInstaller failed to build dedupCopy.
    exit /b 1
)

echo Build complete: "%~dp0dist\dedupCopy.exe"
