#!/usr/bin/env bash
set -euo pipefail

# Name of virtualenv folder
VENV_DIR=".venv_cricket"

echo "==> Creating virtual environment ($VENV_DIR) if missing..."
if [ ! -d "$VENV_DIR" ]; then
  python3 -m venv "$VENV_DIR"
fi

# Activate venv
# shellcheck source=/dev/null
source "$VENV_DIR/bin/activate"

echo "==> Upgrading pip, setuptools, wheel..."
python -m pip install --upgrade pip setuptools wheel

echo "==> Installing required Python packages..."
python -m pip install pyttsx3 pygame

echo "==> Running CricketGame.py"
# Run the script with unbuffered output so prints appear immediately
python -u CricketGame.py

# deactivate venv (optional)
deactivate || true
echo "==> Done."
