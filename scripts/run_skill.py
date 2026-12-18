#!/usr/bin/env python3
"""Python runner and input validator for seo-onpage-brief-outline-builder."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "306",
  "slug": "seo-onpage-brief-outline-builder",
  "title": "Building Research-Backed SEO Content Briefs and Heading Outlines",
  "description": "Produces comprehensive, writer-ready SEO content briefs grounded in live SERP analysis, competitor gap synthesis, search intent alignment, and information-gain angles.",
  "category": "SEO, Content & Copywriting",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Target Keyword & Secondary Terms",
      "detail": "Primary keyword cluster, monthly demand, and closely related semantic modifiers."
    },
    {
      "field": "SERP Competitor Snapshot",
      "detail": "Top 5-10 ranking URLs, their content formats, heading structures, and obvious content gaps."
    },
    {
      "field": "Product & SME Angle",
      "detail": "Unique proprietary data, product workflows, or expert viewpoints that differentiate the piece."
    },
    {
      "field": "URL & Funnel Metadata",
      "detail": "Planned URL slug, funnel stage (TOFU/MOFU/BOFU), and primary conversion CTA."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Lock Intent, Audience, and Information-Gain Hook",
      "actions": [
        "Define the exact reader persona, their problem state, and the SERP's dominant format.",
        "State the unique information-gain angle (original benchmark, framework, calculator, or practitioner teardown) that beats existing results."
      ]
    },
    {
      "stepTitle": "Draft Metadata and Opening Requirements",
      "actions": [
        "Write 2-3 title tag options (<= 60 chars), a compelling meta description (<= 155 chars), and the clean URL slug.",
        "Specify the opening hook requirement so the intro validates the reader's problem and delivers immediate value within 100 words."
      ]
    },
    {
      "stepTitle": "Architect the H1-H3 Outline",
      "actions": [
        "Map logical H2 and H3 headings covering all mandatory SERP subtopics plus differentiated deep-dive sections.",
        "Attach 2-4 specific bullet points, examples, or questions to answer under each heading."
      ]
    },
    {
      "stepTitle": "Specify Visuals, Tables, and Internal Links",
      "actions": [
        "List required comparison tables, diagrams, code snippets, or screenshots so the piece is scannable.",
        "Provide 3-5 exact internal links (with anchor guidance) and 2-3 authoritative external source types to cite."
      ]
    },
    {
      "stepTitle": "Add Writer Guardrails and Acceptance Criteria",
      "actions": [
        "Note brand voice rules, claims to avoid, and product-mention placement guidelines.",
        "Include a pre-submission checklist for the writer and editor."
      ]
    }
  ],
  "rules": [
    "Title Tag Budget: 50-60 characters (or <= 580px) with primary keyword near the front.",
    "Meta Description Budget: 140-155 characters summarizing the core benefit and reason to click.",
    "Information Gain Rule: Every brief must include at least 1 section or asset absent from all top-3 SERP competitors."
  ],
  "pitfalls": [
    "Sending writers a raw list of 40 NLP keywords without explaining how they fit into a coherent narrative.",
    "Setting arbitrary word-count minimums (for example, 'must be 3,500 words') that encourage fluff.",
    "Omitting internal linking targets and product CTA guidance until after the draft is written."
  ],
  "checklist": [
    "Complete SEO Content Brief document with intent, persona, slug, title tag, meta description, and unique angle.",
    "Detailed H1/H2/H3 outline with section-level talking points and target formatting (tables, lists, callouts).",
    "Internal linking and authoritative external citation plan.",
    "Writer acceptance checklist covering accuracy, scannability, and CTA alignment."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
