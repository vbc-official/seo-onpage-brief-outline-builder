#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="306"
SKILL_SLUG="seo-onpage-brief-outline-builder"
REPO_URL="https://github.com/vbc-official/seo-onpage-brief-outline-builder.git"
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
  printf '  - %s: %s\n' "Target Keyword & Secondary Terms" "Primary keyword cluster, monthly demand, and closely related semantic modifiers."
  printf '  - %s: %s\n' "SERP Competitor Snapshot" "Top 5-10 ranking URLs, their content formats, heading structures, and obvious content gaps."
  printf '  - %s: %s\n' "Product & SME Angle" "Unique proprietary data, product workflows, or expert viewpoints that differentiate the piece."
  printf '  - %s: %s\n' "URL & Funnel Metadata" "Planned URL slug, funnel stage (TOFU/MOFU/BOFU), and primary conversion CTA."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Complete SEO Content Brief document with intent, persona, slug, title tag, meta description, and unique angle."
  printf '%s\n' "2. [ ] Detailed H1/H2/H3 outline with section-level talking points and target formatting (tables, lists, callouts)."
  printf '%s\n' "3. [ ] Internal linking and authoritative external citation plan."
  printf '%s\n' "4. [ ] Writer acceptance checklist covering accuracy, scannability, and CTA alignment."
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
