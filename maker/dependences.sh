#!/bin/bash
# Usage: ./setup.sh <project_type> <backend>
# project_type: research / python
# backend: torch / keras / jax

set -e  # exit on error

# Initialize uv
uv init

# Base dependencies
if [ "$1" == "research" ]; then
    DEPENDENCIES="transformers pandas numpy typer unittest wandb matplotlib"
else
    DEPENDENCIES="numpy pandas matplotlib typer unittest"
fi

# Add backend-specific dependencies
if [ "$2" == "torch" ]; then
    DEPENDENCIES="$DEPENDENCIES torch"
elif [ "$2" == "keras" ]; then
    DEPENDENCIES="$DEPENDENCIES keras"
else
    DEPENDENCIES="$DEPENDENCIES jax"
fi

# Install all dependencies via uv
uv pip install $DEPENDENCIES

# Initialize git repository
git init

echo "✅ Setup complete!"
