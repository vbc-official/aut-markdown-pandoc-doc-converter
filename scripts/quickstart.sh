#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="242"
SKILL_SLUG="aut-markdown-pandoc-doc-converter"
REPO_URL="https://github.com/vbc-official/aut-markdown-pandoc-doc-converter.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Source & Target Formats" "Input format (`markdown`, `gfm`, `docx`, `html`) and output format(s) (`docx`, `pdf`, `html5`, `epub`)."
  printf '  - %s: %s\n' "Styling & Templates" "Reference `.docx` path, CSS stylesheet for HTML, or PDF engine (`xelatex`, `lualatex`, `typst`, `weasyprint`)."
  printf '  - %s: %s\n' "Assets & Citations" "Image directories (`--resource-path`), `.bib`/CSL bibliography files, and diagram handling (Mermaid/SVG)."
  printf '  - %s: %s\n' "Batch or CI Requirements" "Single multi-chapter merge vs. 1-to-1 folder conversion and required output naming."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Versioned `pandoc-defaults.yaml` and `reference.docx` or PDF/HTML template."
  printf '%s\n' "2. [ ] Optional Lua filter for custom callouts/page-breaks."
  printf '%s\n' "3. [ ] Batch build script or Makefile target with `--extract-media` / `--resource-path` configured."
  printf '%s\n' "4. [ ] Verified output PDF/DOCX/Markdown with intact images, tables, and TOC."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
