---
name: aut-markdown-pandoc-doc-converter
description: >-
  Use when: Generating polished branded `.docx` or `.pdf` reports directly from version-controlled Markdown sources. Builds reproducible Pandoc document conversion pipelines from Markdown to DOCX, PDF (via XeLaTeX/Typst), HTML, and EPUB using defaults files, reference templates, and Lua filters. Produces: Versioned `pandoc-defaults.yaml` and `reference.docx` or PDF/HTML template. | Kích hoạt khi cần: Chuyển đổi tài liệu Markdown, DOCX, HTML và LaTeX chuyên nghiệp với Pandoc - Xây dựng quy trình chuyển đổi tài liệu tái lập được từ Markdown sang DOCX, PDF (qua XeLaTeX/Typst), HTML và EPUB bằng file defaults, mẫu tham chiếu và bộ lọc Lua của Pandoc..
---

# Converting Markdown, DOCX, HTML, and LaTeX Documents with Pandoc (Chuyển đổi tài liệu Markdown, DOCX, HTML và LaTeX chuyên nghiệp với Pandoc)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Workflow Automation & Scripting | **Repository:** `vbc-official/aut-markdown-pandoc-doc-converter`
> **VI Summary:** Xây dựng quy trình chuyển đổi tài liệu tái lập được từ Markdown sang DOCX, PDF (qua XeLaTeX/Typst), HTML và EPUB bằng file defaults, mẫu tham chiếu và bộ lọc Lua của Pandoc.

## 1. When to Use / Khi nào kích hoạt
- Generating polished branded `.docx` or `.pdf` reports directly from version-controlled Markdown sources.
- Batch-converting legacy `.docx` or `.html` documents into clean GitHub-Flavored Markdown with extracted media.
- Adding custom callouts, page breaks, or table styling across all exports via Pandoc Lua filters and reference templates.
- Setting up CI/CD documentation builds where every commit produces reproducible PDF/DOCX artifacts.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Keep Pandoc configuration in a versioned `defaults.yaml` file rather than sprawling 20-flag shell commands.
- Use a customized `--reference-doc=template.docx` for corporate Word styling instead of post-editing generated `.docx` files manually.
- Pin exact `--from` extensions (e.g. `markdown+yaml_metadata_block+pipe_tables+fenced_divs`) and `--resource-path` for images.
- Prefer lightweight Lua filters (`--lua-filter`) over external Python/JSON filters for speed and zero runtime dependencies.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Source & Target Formats** | Input format (`markdown`, `gfm`, `docx`, `html`) and output format(s) (`docx`, `pdf`, `html5`, `epub`). |
| **Styling & Templates** | Reference `.docx` path, CSS stylesheet for HTML, or PDF engine (`xelatex`, `lualatex`, `typst`, `weasyprint`). |
| **Assets & Citations** | Image directories (`--resource-path`), `.bib`/CSL bibliography files, and diagram handling (Mermaid/SVG). |
| **Batch or CI Requirements** | Single multi-chapter merge vs. 1-to-1 folder conversion and required output naming. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- PDF engine choice: use `xelatex` or `typst` for Unicode/modern system fonts; `pdflatex` fails on many UTF-8 characters.
- DOCX styling rule: edit Word's named Styles inside `reference.docx` (not inline formatting) so Pandoc inherits them.
- Clean Markdown extraction: `pandoc in.docx -t gfm --wrap=none --extract-media=assets -o out.md`.
- Multi-file merge order: pass chapter files explicitly or via `input-files:` in `defaults.yaml` to avoid globbing surprises.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Using `pdflatex` on Markdown containing emojis, CJK, or smart Unicode symbols, causing LaTeX compilation errors.
- [!] Hardcoding relative `../images` paths without setting `--resource-path`, causing missing images when building from another working directory.
- [!] Editing the generated `.docx` directly instead of updating the Markdown source or `reference.docx`.

### Verification Checklist
- [ ] Versioned `pandoc-defaults.yaml` and `reference.docx` or PDF/HTML template.
- [ ] Optional Lua filter for custom callouts/page-breaks.
- [ ] Batch build script or Makefile target with `--extract-media` / `--resource-path` configured.
- [ ] Verified output PDF/DOCX/Markdown with intact images, tables, and TOC.
