#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
Usage: scripts/install-hermes-skills.sh [--target DIR] [--force]

Install every first-level skill bundle in this repository into Hermes Agent by
symlinking <repo>/<skill>/ to ~/.hermes/skills/<skill>/.

Options:
  --target DIR   Hermes skills directory. Default: ${HERMES_HOME:-$HOME/.hermes}/skills
  --force        Replace an existing target symlink or directory.
  -h, --help     Show this help.
EOF
}

repo_root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
target_root="${HERMES_HOME:-$HOME/.hermes}/skills"
force=0

while (($#)); do
  case "$1" in
    --target)
      if (($# < 2)); then
        echo "ERROR: --target requires a directory" >&2
        exit 2
      fi
      target_root="$2"
      shift 2
      ;;
    --force)
      force=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "ERROR: unknown argument: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

mkdir -p "$target_root"

installed=0
skipped=0

for skill_dir in "$repo_root"/*; do
  [[ -d "$skill_dir" ]] || continue
  [[ -f "$skill_dir/SKILL.md" ]] || continue

  skill_name="$(basename "$skill_dir")"
  target="$target_root/$skill_name"

  if [[ -e "$target" || -L "$target" ]]; then
    if [[ "$force" -eq 1 ]]; then
      rm -rf "$target"
    else
      echo "SKIP  $skill_name -> $target already exists"
      skipped=$((skipped + 1))
      continue
    fi
  fi

  ln -s "$skill_dir" "$target"
  echo "LINK  $skill_name -> $target"
  installed=$((installed + 1))
done

echo "Installed: $installed, skipped: $skipped"
echo "Hermes skills directory: $target_root"

if command -v hermes >/dev/null 2>&1; then
  echo
  echo "Hermes can inspect the installed skills with:"
  echo "  hermes skills list --source local"
  echo "  hermes skills audit"
fi
