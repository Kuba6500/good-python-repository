#!/usr/bin/env bash

set -euo pipefail

if [ ! -x ".venv/bin/pylint" ]; then
    echo "Brak środowiska .venv."
    echo "Uruchom najpierw: bash scripts/create_venv.sh"
    exit 1
fi

.venv/bin/pylint app tests