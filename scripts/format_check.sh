#!/usr/bin/env bash

set -euo pipefail

if [ -f ".venv/Scripts/python.exe" ]; then
    PYTHON=".venv/Scripts/python.exe"
else
    PYTHON=".venv/bin/python"
fi

"$PYTHON" -m black --check app tests