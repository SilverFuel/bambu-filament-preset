#!/usr/bin/env bash
set -euo pipefail

REPO="SilverFuel/bambu-filament-preset"
SKILL_NAME="bambu-filament-preset"
SCRIPT_DIR=""

if [[ -n "${BASH_SOURCE[0]:-}" && -f "${BASH_SOURCE[0]}" ]]; then
  SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
fi

usage() {
  cat <<'EOF'
Install the bambu-filament-preset skill for Claude, ChatGPT/Codex, and Gemini.

Usage:
  ./install.sh [options]

Options:
  --all          Install for Claude Code, Codex, Gemini CLI, and Antigravity
  --claude       Install for Claude Code (~/.claude/skills)
  --codex        Install for OpenAI Codex CLI / App (~/.codex/skills)
  --chatgpt      Alias for --codex
  --gemini       Install for Gemini CLI (~/.gemini/skills)
  --antigravity  Install for Google Antigravity (~/.gemini/config/skills)
  --agents       Install to shared ~/.agents/skills directory
  --bundle       Create bambu-filament-preset.zip for Claude Desktop / claude.ai upload
  -h, --help     Show this help message

If no target flags are passed, installs to any detected local agent config directories
(~/.claude, ~/.codex, ~/.gemini, ~/.gemini/config) or defaults to --all.
EOF
}

TARGETS=()
MAKE_BUNDLE=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --all)
      TARGETS+=(claude codex gemini antigravity)
      ;;
    --claude)
      TARGETS+=(claude)
      ;;
    --codex|--chatgpt)
      TARGETS+=(codex)
      ;;
    --gemini)
      TARGETS+=(gemini)
      ;;
    --antigravity)
      TARGETS+=(antigravity)
      ;;
    --agents)
      TARGETS+=(agents)
      ;;
    --bundle)
      MAKE_BUNDLE=1
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
  shift
done

# Auto-detect installed agents when no flags are provided.
if [[ ${#TARGETS[@]} -eq 0 && $MAKE_BUNDLE -eq 0 ]]; then
  [[ -d "$HOME/.claude" ]] && TARGETS+=(claude)
  [[ -d "$HOME/.codex" ]] && TARGETS+=(codex)
  [[ -d "$HOME/.gemini/config" ]] && TARGETS+=(antigravity)
  [[ -d "$HOME/.gemini" ]] && TARGETS+=(gemini)
  if [[ ${#TARGETS[@]} -eq 0 ]]; then
    TARGETS=(claude codex gemini antigravity)
  fi
fi

# Locate source files (local checkout or download tarball when piped via curl).
TMP_DIR=""
cleanup() {
  if [[ -n "$TMP_DIR" && -d "$TMP_DIR" ]]; then
    rm -rf "$TMP_DIR"
  fi
}
trap cleanup EXIT

if [[ -n "$SCRIPT_DIR" && -f "$SCRIPT_DIR/SKILL.md" ]]; then
  SRC_DIR="$SCRIPT_DIR"
else
  TMP_DIR="$(mktemp -d)"
  echo "Downloading $REPO..."
  curl -fsSL "https://github.com/$REPO/archive/refs/heads/main.tar.gz" \
    | tar -xz -C "$TMP_DIR"
  SRC_DIR="$TMP_DIR/${SKILL_NAME}-main"
fi

copy_skill() {
  local dest="$1"
  mkdir -p "$dest/references" "$dest/scripts"
  cp "$SRC_DIR/SKILL.md" "$dest/SKILL.md"
  cp "$SRC_DIR/references/"*.md "$dest/references/"
  cp "$SRC_DIR/references/"*.json "$dest/references/"
  cp "$SRC_DIR/scripts/"*.py "$dest/scripts/"
  chmod +x "$dest/scripts/add_filament.py"
}

# Deduplicate targets while preserving order.
SEEN=""
for target in "${TARGETS[@]}"; do
  case " $SEEN " in
    *" $target "*) continue ;;
  esac
  SEEN="$SEEN $target"

  case "$target" in
    claude)
      dest="$HOME/.claude/skills/$SKILL_NAME"
      label="Claude Code"
      ;;
    codex)
      dest="$HOME/.codex/skills/$SKILL_NAME"
      label="OpenAI Codex (ChatGPT)"
      ;;
    gemini)
      dest="$HOME/.gemini/skills/$SKILL_NAME"
      label="Gemini CLI"
      ;;
    antigravity)
      dest="$HOME/.gemini/config/skills/$SKILL_NAME"
      label="Google Antigravity"
      ;;
    agents)
      dest="$HOME/.agents/skills/$SKILL_NAME"
      label="Shared ~/.agents/skills"
      ;;
  esac

  copy_skill "$dest"
  echo "✓ Installed for $label -> $dest"
done

if [[ $MAKE_BUNDLE -eq 1 ]]; then
  if ! command -v zip >/dev/null 2>&1; then
    echo "error: 'zip' command not found" >&2
    exit 1
  fi
  BUNDLE_STAGE="$(mktemp -d)"
  copy_skill "$BUNDLE_STAGE/$SKILL_NAME"
  OUT_ZIP="$(pwd)/${SKILL_NAME}.zip"
  rm -f "$OUT_ZIP"
  (cd "$BUNDLE_STAGE" && zip -qr "$OUT_ZIP" "$SKILL_NAME")
  rm -rf "$BUNDLE_STAGE"
  echo "✓ Created upload bundle -> $OUT_ZIP"
  echo "  Upload in Claude Desktop / claude.ai: Settings -> Capabilities -> Skills -> Upload skill"
fi
