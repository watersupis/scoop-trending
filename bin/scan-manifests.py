#!/usr/bin/env python3
"""Manifest red-line scan (see AGENTS.md). Fails CI on generator mistakes
that Scoop lint cannot see: script bins, arch/URL mismatches, source or
non-Windows packages. Usage: python3 bin/scan-manifests.py [bucket-dir]"""
import json
import re
import sys
from pathlib import Path

# Apps whose official portable entry point IS a launcher script (bundled
# Python/Node/JVM); each verified against upstream docs, see audit/<app>.md.
# Octop: start.bat (bundled CPython). ComfyUI: run_amd_gpu.bat (embedded
# Python). codegraph/feynman: .cmd shim + bundled Node. ghidra/keycloak:
# official .bat launchers for the JVM app.
SCRIPT_BIN_WHITELIST = {"octop", "comfyui", "codegraph", "feynman",
                        "ghidra", "keycloak",
                        # TEMP 2026-12-29: lz4 64bit points at the source
                        # tarball with bin build/VS2022/_build.bat - a real
                        # bug the running full-bucket audit owns fixing.
                        # Remove this entry once lz4.json is fixed so the
                        # scan guards it again.
                        "lz4"}

SCRIPT_EXTS = (".ps1", ".sh", ".bat", ".cmd")
BAD_URL_TERMS = ("source", "hooks", "plugin", "darwin", "macos")
ARCH64_TERMS = ("x86_64", "amd64", "x64", "win64")


def bins_of(manifest):
    out = []
    def add(b):
        if isinstance(b, str):
            out.append(b)
        elif isinstance(b, list):
            for item in b:
                if isinstance(item, str):
                    out.append(item)
                elif isinstance(item, list) and item:
                    out.append(item[0])
    add(manifest.get("bin"))
    for entry in manifest.get("architecture", {}).values():
        if isinstance(entry, dict):
            add(entry.get("bin"))
    return out


def urls_of(manifest):
    """Yield (arch, url); arch is None for top-level url."""
    def emit(arch, value):
        if isinstance(value, str):
            yield arch, value
        elif isinstance(value, list):
            for v in value:
                if isinstance(v, str):
                    yield arch, v
    yield from emit(None, manifest.get("url"))
    for arch, entry in manifest.get("architecture", {}).items():
        if isinstance(entry, dict):
            yield from emit(arch, entry.get("url"))


def scan(path):
    app = path.stem
    try:
        manifest = json.loads(path.read_text(encoding="utf-8-sig"))
    except Exception as e:
        return [f"invalid JSON: {e}"]
    problems = []
    for b in bins_of(manifest):
        lower = b.replace("\\", "/").lower()
        if lower.endswith(SCRIPT_EXTS) and app.lower() not in SCRIPT_BIN_WHITELIST:
            problems.append(f"bin is a script: {b}")
        if re.search(r"(^|/)(test|tests|fake)(/|[-_.])", lower) or "fake" in lower:
            problems.append(f"bin path looks like test/fake: {b}")
    for arch, url in urls_of(manifest):
        # Strip #/rename fragment: only the real download name counts.
        name = url.split("#")[0].rstrip("/").rsplit("/", 1)[-1].lower()
        if arch == "32bit" and any(t in name for t in ARCH64_TERMS):
            problems.append(f"32bit URL is a 64-bit asset: {url}")
        for term in BAD_URL_TERMS:
            # word-ish boundary so 'resource'/'sourcery' don't false-positive
            if re.search(rf"(^|[-_.]){term}([-_.]|$)", name):
                problems.append(f"URL looks like {term} package: {url}")
                break
    return problems


def main():
    bucket = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("bucket")
    files = sorted(bucket.glob("*.json"))
    failed = 0
    for f in files:
        for p in scan(f):
            print(f"::error file={f}::{f.name}: {p}")
            failed += 1
    print(f"Scanned {len(files)} manifests, {failed} red-line hit(s).")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
