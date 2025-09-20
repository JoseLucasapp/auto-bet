#!/bin/bash
set -e

VENV_PATH="venv"

OS="$(uname -s | tr '[:upper:]' '[:lower:]')"

echo "Detecting operating system..."
case "$OS" in
    linux*)   PLATFORM="Linux" ;;
    darwin*)  PLATFORM="MacOS" ;;
    msys*|cygwin*|mingw*) PLATFORM="Windows" ;;
    *)        PLATFORM="Unknown" ;;
esac
echo "Running on: $PLATFORM"

if [ ! -d "$VENV_PATH" ]; then
    echo "Creating virtual environment at $VENV_PATH..."
    python -m venv "$VENV_PATH"
fi

echo "Activating virtual environment..."
if [ "$PLATFORM" = "Windows" ]; then
    source "$VENV_PATH/Scripts/activate"
else
    source "$VENV_PATH/bin/activate"
fi

if [ -f "requirements.txt" ]; then
    echo "Installing dependencies..."
    pip install -r requirements.txt
fi

echo "Running"
python __init__.py