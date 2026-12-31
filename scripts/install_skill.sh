#!/usr/bin/env bash
set -euo pipefail

# Safe, non-destructive installer & SHA-256 parity checker for ChainForge (`chainforge`).
# Preserves all other existing skills in ~/.codex/skills and ~/.claude/skills.

SKILL_NAME="chainforge"
SRC_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
CODEX_DST="${HOME}/.codex/skills/${SKILL_NAME}"
CLAUDE_DST="${HOME}/.claude/skills/${SKILL_NAME}"

MODE=""
TARGETS=("${CODEX_DST}" "${CLAUDE_DST}")

usage() {
  cat <<EOF
Usage: $(basename "$0") (--dry-run | --install | --check) [--target <dir>]

Modes:
  --dry-run   Show what would be copied without modifying the filesystem
  --install   Install/update ONLY ${SKILL_NAME} from canonical source (never touches other skills)
  --check     Verify SHA-256 byte-for-byte parity between canonical source and installed targets
EOF
}

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run) MODE="dry-run"; shift ;;
    --install) MODE="install"; shift ;;
    --check)   MODE="check"; shift ;;
    --target)
      [[ $# -ge 2 ]] || { echo "ERROR: --target requires a directory" >&2; exit 1; }
      TARGETS=("$2")
      shift 2
      ;;
    -h|--help) usage; exit 0 ;;
    *) echo "ERROR: Unknown argument: $1" >&2; usage; exit 1 ;;
  esac
done

[[ -n "${MODE}" ]] || { usage; exit 1; }
[[ -f "${SRC_DIR}/SKILL.md" ]] || { echo "ERROR: SKILL.md not found in ${SRC_DIR}" >&2; exit 1; }

hash_tree() {
  local base="$1"
  (
    cd "${base}"
    find . -type f \
      ! -path './.git/*' \
      ! -path './.github/*' \
      ! -name '.gitignore' \
      ! -name '.DS_Store' \
      ! -path '*/__pycache__/*' \
      | LC_ALL=C sort | xargs shasum -a 256
  )
}

if [[ "${MODE}" == "dry-run" ]]; then
  echo "Canonical source: ${SRC_DIR}"
  for dst in "${TARGETS[@]}"; do
    echo "Would install to: ${dst} (preserving all sibling skills in $(dirname "${dst}"))"
    if [[ -d "${dst}" ]]; then
      echo "  Note: existing ${dst} would be replaced cleanly (same skill name only)."
    fi
  done
  exit 0
fi

if [[ "${MODE}" == "install" ]]; then
  for dst in "${TARGETS[@]}"; do
    parent="$(dirname "${dst}")"
    [[ "$(basename "${dst}")" == "${SKILL_NAME}" ]] || { echo "ERROR: Refusing to modify target not named ${SKILL_NAME}: ${dst}" >&2; exit 1; }
    mkdir -p "${parent}"
    tmp_dir="$(mktemp -d "${parent}/.${SKILL_NAME}.tmp.XXXXXX")"
    cp -R "${SRC_DIR}/." "${tmp_dir}/"
    rm -rf "${tmp_dir}/.git" "${tmp_dir}/.github" "${tmp_dir}/.gitignore"
    find "${tmp_dir}" \( -name '.DS_Store' -o -name '__pycache__' \) -exec rm -rf {} + 2>/dev/null || true
    chmod 755 "${tmp_dir}"
    chmod +x "${tmp_dir}/scripts/install_skill.sh" "${tmp_dir}/scripts/validate_skill.py"
    if [[ -e "${dst}" ]]; then
      rm -rf "${dst}"
    fi
    mv "${tmp_dir}" "${dst}"
    echo "Installed: ${dst}"
  done
  exit 0
fi

if [[ "${MODE}" == "check" ]]; then
  src_hash="$(hash_tree "${SRC_DIR}")"
  fail=0
  for dst in "${TARGETS[@]}"; do
    if [[ ! -d "${dst}" ]]; then
      echo "FAIL: Missing installed target: ${dst}"
      fail=1
      continue
    fi
    dst_hash="$(hash_tree "${dst}")"
    if [[ "${src_hash}" == "${dst_hash}" ]]; then
      file_count="$(printf '%s\n' "${dst_hash}" | wc -l | tr -d ' ')"
      echo "PASS: Exact SHA-256 parity (${file_count} files) -> ${dst}"
    else
      echo "FAIL: Parity drift detected in ${dst}"
      diff -u <(printf '%s\n' "${src_hash}") <(printf '%s\n' "${dst_hash}") || true
      fail=1
    fi
  done
  exit "${fail}"
fi
