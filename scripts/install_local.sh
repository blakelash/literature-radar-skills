#!/usr/bin/env bash
set -euo pipefail

REPO_DIR="$(cd "$(dirname "$0")/.." && pwd)"
SRC_DIR="$REPO_DIR/skills/research"
DEST_DIR="$HOME/.hermes/skills/research"

mkdir -p "$DEST_DIR"
for skill_dir in "$SRC_DIR"/*; do
  [ -d "$skill_dir" ] || continue
  base="$(basename "$skill_dir")"
  rm -rf "$DEST_DIR/$base"
  cp -R "$skill_dir" "$DEST_DIR/$base"
done

echo "Installed research skills to: $DEST_DIR"
