# Converting Markdown, DOCX, HTML, and LaTeX Documents with Pandoc (Chuyển đổi tài liệu Markdown, DOCX, HTML và LaTeX chuyên nghiệp với Pandoc)

> **Category / Danh mục:** Workflow Automation & Scripting | **Repository:** `vbc-official/aut-markdown-pandoc-doc-converter` | **License:** MIT

- **EN:** Builds reproducible Pandoc document conversion pipelines from Markdown to DOCX, PDF (via XeLaTeX/Typst), HTML, and EPUB using defaults files, reference templates, and Lua filters.
- **VI:** **Chuyển đổi tài liệu Markdown, DOCX, HTML và LaTeX chuyên nghiệp với Pandoc** - Xây dựng quy trình chuyển đổi tài liệu tái lập được từ Markdown sang DOCX, PDF (qua XeLaTeX/Typst), HTML và EPUB bằng file defaults, mẫu tham chiếu và bộ lọc Lua của Pandoc.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Converting Markdown, DOCX, HTML, and LaTeX Documents with Pandoc** (**Chuyển đổi tài liệu Markdown, DOCX, HTML và LaTeX chuyên nghiệp với Pandoc**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Generating polished branded `.docx` or `.pdf` reports directly from version-controlled Markdown sources.
- Batch-converting legacy `.docx` or `.html` documents into clean GitHub-Flavored Markdown with extracted media.
- Adding custom callouts, page breaks, or table styling across all exports via Pandoc Lua filters and reference templates.
- Setting up CI/CD documentation builds where every commit produces reproducible PDF/DOCX artifacts.

**Sample Prompts (EN / VI):**
- *"Use `aut-markdown-pandoc-doc-converter` to execute Converting Markdown, DOCX, HTML, and LaTeX Documents with Pandoc for my current project."*
- *"Áp dụng skill `aut-markdown-pandoc-doc-converter` (Chuyển đổi tài liệu Markdown, DOCX, HTML và LaTeX chuyên nghiệp với Pandoc) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Converting Markdown, DOCX, HTML, and LaTeX Documents with Pandoc."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Keep Pandoc configuration in a versioned `defaults.yaml` file rather than sprawling 20-flag shell commands.
- Use a customized `--reference-doc=template.docx` for corporate Word styling instead of post-editing generated `.docx` files manually.
- Pin exact `--from` extensions (e.g. `markdown+yaml_metadata_block+pipe_tables+fenced_divs`) and `--resource-path` for images.
- Prefer lightweight Lua filters (`--lua-filter`) over external Python/JSON filters for speed and zero runtime dependencies.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Source & Target Formats** | Input format (`markdown`, `gfm`, `docx`, `html`) and output format(s) (`docx`, `pdf`, `html5`, `epub`). |
| **Styling & Templates** | Reference `.docx` path, CSS stylesheet for HTML, or PDF engine (`xelatex`, `lualatex`, `typst`, `weasyprint`). |
| **Assets & Citations** | Image directories (`--resource-path`), `.bib`/CSL bibliography files, and diagram handling (Mermaid/SVG). |
| **Batch or CI Requirements** | Single multi-chapter merge vs. 1-to-1 folder conversion and required output naming. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Source & Target Formats": "<Input format (`markdown`, `gfm`, `docx`, `html`)>",
  "Styling & Templates": "<Reference `.docx` path, CSS stylesheet for HTML,>",
  "Assets & Citations": "<Image directories (`--resource-path`), `.bib`/CS>",
  "Batch or CI Requirements": "<Single multi-chapter merge vs. 1-to-1 folder con>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Author Pandoc Defaults File
  - Create `pandoc-defaults.yaml` specifying `from`, `to`, `toc`, `number-sections`, `resource-path`, and `pdf-engine`.
  - Configure YAML frontmatter metadata (`title`, `author`, `date`, `lang`) consistently in source Markdown files.

### Step 2: Configure Templates and Styling
  - Generate a starter Word template (`pandoc -o reference.docx --print-default-data-file reference.docx`) and customize its Styles (Heading 1, Normal, Table).
  - For PDF via XeLaTeX/Typst, set clean fonts (`mainfont`, `monofont`), margins, and header/footer variables.

### Step 3: Add Lua Filters for Custom Blocks
  - Write a small Lua filter to transform fenced divs (`::: note`) into styled Word callouts or LaTeX/HTML boxes.
  - Handle relative image paths and SVG-to-PDF/PNG conversion if targeting engines that lack native SVG support.

### Step 4: Run Batch Conversion with Strict Checks
  - Invoke `pandoc --defaults=pandoc-defaults.yaml` and fail the build on missing images or broken cross-references (`--fail-if-warnings` when appropriate).
  - For DOCX-to-Markdown migrations, use `--extract-media=./media` and `--wrap=none` for clean diffs.

### Step 5: Inspect Rendered Output
  - Verify table column widths, code block wrapping, heading hierarchy, and embedded image resolution in the output PDF/DOCX.
  - Confirm citations and table of contents page numbers render accurately.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- PDF engine choice: use `xelatex` or `typst` for Unicode/modern system fonts; `pdflatex` fails on many UTF-8 characters.
- DOCX styling rule: edit Word's named Styles inside `reference.docx` (not inline formatting) so Pandoc inherits them.
- Clean Markdown extraction: `pandoc in.docx -t gfm --wrap=none --extract-media=assets -o out.md`.
- Multi-file merge order: pass chapter files explicitly or via `input-files:` in `defaults.yaml` to avoid globbing surprises.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Using `pdflatex` on Markdown containing emojis, CJK, or smart Unicode symbols, causing LaTeX compilation errors.
- [!] Hardcoding relative `../images` paths without setting `--resource-path`, causing missing images when building from another working directory.
- [!] Editing the generated `.docx` directly instead of updating the Markdown source or `reference.docx`.

### Verification Checklist
- [ ] Versioned `pandoc-defaults.yaml` and `reference.docx` or PDF/HTML template.
- [ ] Optional Lua filter for custom callouts/page-breaks.
- [ ] Batch build script or Makefile target with `--extract-media` / `--resource-path` configured.
- [ ] Verified output PDF/DOCX/Markdown with intact images, tables, and TOC.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/aut-markdown-pandoc-doc-converter.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\aut-markdown-pandoc-doc-converter` (Windows) or `~/.gemini/config/plugins/aut-markdown-pandoc-doc-converter` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/aut-markdown-pandoc-doc-converter/` into `.agents/skills/aut-markdown-pandoc-doc-converter` or `.claude/skills/aut-markdown-pandoc-doc-converter`.

### Repository Layout / Cấu trúc tệp
```text
aut-markdown-pandoc-doc-converter/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/aut-markdown-pandoc-doc-converter/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
