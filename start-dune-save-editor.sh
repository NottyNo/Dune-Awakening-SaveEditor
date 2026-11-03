#!/usr/bin/env sh
# Starts the Dune Awakening Save Editor on Linux. Run with --check to only report what it found.
cd "$(dirname "$0")" || exit 1

PY=""
for candidate in python3 python; do
    if command -v "$candidate" >/dev/null 2>&1 &&
        "$candidate" -c 'import sys, tkinter; sys.exit(0 if sys.version_info >= (3, 11) else 1)' 2>/dev/null; then
        PY="$candidate"
        break
    fi
done

if [ -z "$PY" ]; then
    echo "Python 3.11 or newer with Tk was not found. Install it, then run this again:"
    echo "  Debian/Ubuntu: sudo apt install python3 python3-tk"
    echo "  Fedora:        sudo dnf install python3 python3-tkinter"
    echo "  Arch:          sudo pacman -S python tk"
    echo "  openSUSE:      sudo zypper install python3 python3-tk"
    exit 1
fi

if [ "$1" = "--check" ]; then
    echo "[check] Using $PY"
    exit 0
fi

exec "$PY" run_editor.py
