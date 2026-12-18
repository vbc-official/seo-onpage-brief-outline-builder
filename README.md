# Building Research-Backed SEO Content Briefs and Heading Outlines (Lập SEO Content Brief và dàn ý Heading dựa trên nghiên cứu SERP)

> **Category / Danh mục:** SEO, Content & Copywriting | **Repository:** `vbc-official/seo-onpage-brief-outline-builder` | **License:** MIT

- **EN:** Produces comprehensive, writer-ready SEO content briefs grounded in live SERP analysis, competitor gap synthesis, search intent alignment, and information-gain angles.
- **VI:** **Lập SEO Content Brief và dàn ý Heading dựa trên nghiên cứu SERP** - Tạo bản tóm tắt nội dung SEO hoàn chỉnh cho người viết dựa trên phân tích SERP thực tế, khoảng trống đối thủ, ý định tìm kiếm và góc nhìn gia tăng giá trị thông tin.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Building Research-Backed SEO Content Briefs and Heading Outlines** (**Lập SEO Content Brief và dàn ý Heading dựa trên nghiên cứu SERP**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Commissioning new blog posts, guides, or landing pages to internal writers or freelance subject-matter experts.
- Standardizing content quality so writers hit search intent and structural requirements on the first draft.
- Planning a content refresh where an existing article needs an upgraded outline to beat current top-3 results.
- Preventing off-target drafts that miss mandatory subtopics or fail to connect back to the product.

**Sample Prompts (EN / VI):**
- *"Use `seo-onpage-brief-outline-builder` to execute Building Research-Backed SEO Content Briefs and Heading Outlines for my current project."*
- *"Áp dụng skill `seo-onpage-brief-outline-builder` (Lập SEO Content Brief và dàn ý Heading dựa trên nghiên cứu SERP) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Building Research-Backed SEO Content Briefs and Heading Outlines."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- A great brief synthesizes what the top 5 SERP results cover AND identifies the missing information-gain angle that makes our page superior.
- Specify exact search intent, target reader, and desired post-read action before listing a single heading.
- Provide a clean H1/H2/H3 skeleton with bulleted talking points per section, not vague keyword-stuffed word counts.
- Include internal link targets, external primary-source needs, and visual/table requirements upfront.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Target Keyword & Secondary Terms** | Primary keyword cluster, monthly demand, and closely related semantic modifiers. |
| **SERP Competitor Snapshot** | Top 5-10 ranking URLs, their content formats, heading structures, and obvious content gaps. |
| **Product & SME Angle** | Unique proprietary data, product workflows, or expert viewpoints that differentiate the piece. |
| **URL & Funnel Metadata** | Planned URL slug, funnel stage (TOFU/MOFU/BOFU), and primary conversion CTA. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Target Keyword & Secondary Terms": "<Primary keyword cluster, monthly demand, and clo>",
  "SERP Competitor Snapshot": "<Top 5-10 ranking URLs, their content formats, he>",
  "Product & SME Angle": "<Unique proprietary data, product workflows, or e>",
  "URL & Funnel Metadata": "<Planned URL slug, funnel stage (TOFU/MOFU/BOFU),>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Lock Intent, Audience, and Information-Gain Hook
  - Define the exact reader persona, their problem state, and the SERP's dominant format.
  - State the unique information-gain angle (original benchmark, framework, calculator, or practitioner teardown) that beats existing results.

### Step 2: Draft Metadata and Opening Requirements
  - Write 2-3 title tag options (<= 60 chars), a compelling meta description (<= 155 chars), and the clean URL slug.
  - Specify the opening hook requirement so the intro validates the reader's problem and delivers immediate value within 100 words.

### Step 3: Architect the H1-H3 Outline
  - Map logical H2 and H3 headings covering all mandatory SERP subtopics plus differentiated deep-dive sections.
  - Attach 2-4 specific bullet points, examples, or questions to answer under each heading.

### Step 4: Specify Visuals, Tables, and Internal Links
  - List required comparison tables, diagrams, code snippets, or screenshots so the piece is scannable.
  - Provide 3-5 exact internal links (with anchor guidance) and 2-3 authoritative external source types to cite.

### Step 5: Add Writer Guardrails and Acceptance Criteria
  - Note brand voice rules, claims to avoid, and product-mention placement guidelines.
  - Include a pre-submission checklist for the writer and editor.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Title Tag Budget: 50-60 characters (or <= 580px) with primary keyword near the front.
- Meta Description Budget: 140-155 characters summarizing the core benefit and reason to click.
- Information Gain Rule: Every brief must include at least 1 section or asset absent from all top-3 SERP competitors.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Sending writers a raw list of 40 NLP keywords without explaining how they fit into a coherent narrative.
- [!] Setting arbitrary word-count minimums (for example, 'must be 3,500 words') that encourage fluff.
- [!] Omitting internal linking targets and product CTA guidance until after the draft is written.

### Verification Checklist
- [ ] Complete SEO Content Brief document with intent, persona, slug, title tag, meta description, and unique angle.
- [ ] Detailed H1/H2/H3 outline with section-level talking points and target formatting (tables, lists, callouts).
- [ ] Internal linking and authoritative external citation plan.
- [ ] Writer acceptance checklist covering accuracy, scannability, and CTA alignment.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/seo-onpage-brief-outline-builder.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\seo-onpage-brief-outline-builder` (Windows) or `~/.gemini/config/plugins/seo-onpage-brief-outline-builder` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/seo-onpage-brief-outline-builder/` into `.agents/skills/seo-onpage-brief-outline-builder` or `.claude/skills/seo-onpage-brief-outline-builder`.

### Repository Layout / Cấu trúc tệp
```text
seo-onpage-brief-outline-builder/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/seo-onpage-brief-outline-builder/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
