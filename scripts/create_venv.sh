#!/usr/bin/env bash

set -euo pipefail

VENV_DIR=".venv"

if command -v py >/dev/null 2>&1; then
    PYTHON_COMMAND="py -3.12"
elif command -v python3 >/dev/null 2>&1; then
    PYTHON_COMMAND="python3"
elif command -v python >/dev/null 2>&1; then
    PYTHON_COMMAND="python"
else
    echo "Nie znaleziono Pythona."
    exit 1
fi

if [ ! -d "$VENV_DIR" ]; then
    echo "Tworzenie środowiska wirtualnego..."
    $PYTHON_COMMAND -m venv "$VENV_DIR"
else
    echo "Środowisko wirtualne już istnieje."
fi

if [ -f "$VENV_DIR/Scripts/python.exe" ]; then
    VENV_PYTHON="$VENV_DIR/Scripts/python.exe"
else
    VENV_PYTHON="$VENV_DIR/bin/python"
fi

"$VENV_PYTHON" -m pip install --upgrade pip
"$VENV_PYTHON" -m pip install -r requirements-dev.txt

echo "Środowisko zostało przygotowane."