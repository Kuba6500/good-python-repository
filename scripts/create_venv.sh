#!/usr/bin/env bash

set -euo pipefail

VENV_DIR=".venv"

if [ ! -d "$VENV_DIR" ]; then
    echo "Tworzenie środowiska wirtualnego..."
    python3 -m venv "$VENV_DIR"
else
    echo "Środowisko wirtualne już istnieje."
fi

echo "Aktualizowanie pip..."
"$VENV_DIR/bin/python" -m pip install --upgrade pip

echo "Instalowanie zależności..."
"$VENV_DIR/bin/python" -m pip install -r requirements-dev.txt

echo "Środowisko zostało przygotowane."