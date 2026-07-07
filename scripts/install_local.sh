#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
SRC="$REPO_DIR/skills/research/literature-radar"
DEST="$HOME/.hermes/skills/research/literature-radar"

mkdir -p "$HOME/.hermes/skills/research"
rm -rf "$DEST"
cp -R "$SRC" "$DEST"

echo "Installed literature-radar skill to: $DEST"
