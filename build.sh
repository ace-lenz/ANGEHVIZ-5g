#!/bin/bash
set -e

echo "=========================================="
echo "  ANGEHVIZ EMPIRE v3.3 — APK Builder"
echo "=========================================="

# Check dependencies
command -v python3 >/dev/null 2>&1 || { echo "python3 required"; exit 1; }

# Install buildozer if missing
if ! command -v buildozer &> /dev/null; then
    echo "[+] Installing buildozer..."
    pip3 install --user buildozer cython virtualenv
fi

# Clean previous builds
echo "[+] Cleaning..."
rm -rf bin/ .buildozer/

# Build APK
echo "[+] Building APK..."
buildozer -v android debug

echo ""
echo "=========================================="
echo "  BUILD COMPLETE"
echo "=========================================="
echo "APK location: bin/*.apk"
ls -lh bin/*.apk 2>/dev/null || echo "Check bin/ directory"
