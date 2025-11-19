#!/bin/bash

PROJECT_ROOT="$(pwd)"
echo "🎯 Creating virtual environment (.playpy)..."
VENV_PATH="$PROJECT_ROOT/.playpy"

# Create the venv if missing
if [ ! -d "$VENV_PATH" ]; then
    echo "⚙️  No virtual environment found. Creating one at:"
    echo "   $VENV_PATH"
    python3.11 -m venv "$VENV_PATH"
    echo "✅ Virtual environment created successfully."
fi



echo "➡ Virtual environment created."

# Activate environment
echo "🔹 Activating AutoGen environment from: $VENV_PATH"
source "$VENV_PATH/bin/activate"
