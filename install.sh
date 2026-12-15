#!/bin/sh
# One-click install into the current project.
#   sh install.sh [codex|claude|cursor|all]     (default: codex)
set -eu
src=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
target=${1:-codex}
install_to() {
  mkdir -p "$1"
  for skill in "$src"/skills/*/; do
    name=$(basename "$skill")
    if [ -e "$1/$name" ]; then echo "skip $1/$name (exists; remove it to reinstall)"; continue; fi
    cp -R "$skill" "$1/$name"; echo "installed $1/$name"
  done
}
case "$target" in
  codex)  install_to ".agents/skills" ;;
  claude) install_to ".claude/skills" ;;
  cursor) install_to ".muse/skills" ;;
  all)    install_to ".agents/skills"; install_to ".claude/skills"; install_to ".muse/skills" ;;
  *) echo "usage: sh install.sh [codex|claude|cursor|all]" >&2; exit 2 ;;
esac
echo "Open a new agent session in this project and ask for an icon set."
