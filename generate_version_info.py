import argparse
import re
from pathlib import Path


VERSION_PATTERN = re.compile(r"(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("version")
    parser.add_argument("output", type=Path)
    args = parser.parse_args()

    match = VERSION_PATTERN.fullmatch(args.version)
    if match is None:
        parser.error("version must use MAJOR.MINOR.PATCH format")

    components = tuple(int(component) for component in match.groups())
    if any(component > 65535 for component in components):
        parser.error("version components must not exceed 65535")

    fixed_version = components + (0,)
    version_tuple = repr(fixed_version)
    resource = f"""VSVersionInfo(
  ffi=FixedFileInfo(
    filevers={version_tuple},
    prodvers={version_tuple},
    mask=0x3f,
    flags=0x0,
    OS=0x40004,
    fileType=0x1,
    subtype=0x0,
    date=(0, 0)
  ),
  kids=[
    StringFileInfo([
      StringTable('040904B0', [
        StringStruct('CompanyName', 'Vipul Soni'),
        StringStruct('FileDescription', 'Duplicate-free File Copy Utility'),
        StringStruct('FileVersion', '{args.version}'),
        StringStruct('InternalName', 'dedupCopy'),
        StringStruct('LegalCopyright', 'Copyright (c) 2026 Vipul'),
        StringStruct('OriginalFilename', 'dedupCopy.exe'),
        StringStruct('ProductName', 'dedupCopy'),
        StringStruct('ProductVersion', '{args.version}')
      ])
    ]),
    VarFileInfo([VarStruct('Translation', [1033, 1200])])
  ]
)
"""
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(resource, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
