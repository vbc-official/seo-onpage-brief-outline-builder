#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
