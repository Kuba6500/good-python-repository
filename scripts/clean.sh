#!/usr/bin/env bash

set -euo pipefail

echo "Usuwanie zbędnych plików..."

find . -type d -name "__pycache__" -prune -exec rm -rf {} +
find . -type d -name ".pytest_cache" -prune -exec rm -rf {} +
find . -type d -name ".pylint.d" -prune -exec rm -rf {} +
find . -type f -name "*.pyc" -delete
find . -type f -name "*.pyo" -delete
find . -type f -name ".coverage" -delete

echo "Repozytorium zostało wyczyszczone."