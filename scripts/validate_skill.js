#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
  "id": "242",
  "slug": "aut-markdown-pandoc-doc-converter",
  "title": "Converting Markdown, DOCX, HTML, and LaTeX Documents with Pandoc",
  "description": "Builds reproducible Pandoc document conversion pipelines from Markdown to DOCX, PDF (via XeLaTeX/Typst), HTML, and EPUB using defaults files, reference templates, and Lua filters.",
  "category": "Workflow Automation & Scripting",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Source & Target Formats",
      "detail": "Input format (`markdown`, `gfm`, `docx`, `html`) and output format(s) (`docx`, `pdf`, `html5`, `epub`)."
    },
    {
      "field": "Styling & Templates",
      "detail": "Reference `.docx` path, CSS stylesheet for HTML, or PDF engine (`xelatex`, `lualatex`, `typst`, `weasyprint`)."
    },
    {
      "field": "Assets & Citations",
      "detail": "Image directories (`--resource-path`), `.bib`/CSL bibliography files, and diagram handling (Mermaid/SVG)."
    },
    {
      "field": "Batch or CI Requirements",
      "detail": "Single multi-chapter merge vs. 1-to-1 folder conversion and required output naming."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Author Pandoc Defaults File",
      "actions": [
        "Create `pandoc-defaults.yaml` specifying `from`, `to`, `toc`, `number-sections`, `resource-path`, and `pdf-engine`.",
        "Configure YAML frontmatter metadata (`title`, `author`, `date`, `lang`) consistently in source Markdown files."
      ]
    },
    {
      "stepTitle": "Configure Templates and Styling",
      "actions": [
        "Generate a starter Word template (`pandoc -o reference.docx --print-default-data-file reference.docx`) and customize its Styles (Heading 1, Normal, Table).",
        "For PDF via XeLaTeX/Typst, set clean fonts (`mainfont`, `monofont`), margins, and header/footer variables."
      ]
    },
    {
      "stepTitle": "Add Lua Filters for Custom Blocks",
      "actions": [
        "Write a small Lua filter to transform fenced divs (`::: note`) into styled Word callouts or LaTeX/HTML boxes.",
        "Handle relative image paths and SVG-to-PDF/PNG conversion if targeting engines that lack native SVG support."
      ]
    },
    {
      "stepTitle": "Run Batch Conversion with Strict Checks",
      "actions": [
        "Invoke `pandoc --defaults=pandoc-defaults.yaml` and fail the build on missing images or broken cross-references (`--fail-if-warnings` when appropriate).",
        "For DOCX-to-Markdown migrations, use `--extract-media=./media` and `--wrap=none` for clean diffs."
      ]
    },
    {
      "stepTitle": "Inspect Rendered Output",
      "actions": [
        "Verify table column widths, code block wrapping, heading hierarchy, and embedded image resolution in the output PDF/DOCX.",
        "Confirm citations and table of contents page numbers render accurately."
      ]
    }
  ],
  "rules": [
    "PDF engine choice: use `xelatex` or `typst` for Unicode/modern system fonts; `pdflatex` fails on many UTF-8 characters.",
    "DOCX styling rule: edit Word's named Styles inside `reference.docx` (not inline formatting) so Pandoc inherits them.",
    "Clean Markdown extraction: `pandoc in.docx -t gfm --wrap=none --extract-media=assets -o out.md`.",
    "Multi-file merge order: pass chapter files explicitly or via `input-files:` in `defaults.yaml` to avoid globbing surprises."
  ],
  "pitfalls": [
    "Using `pdflatex` on Markdown containing emojis, CJK, or smart Unicode symbols, causing LaTeX compilation errors.",
    "Hardcoding relative `../images` paths without setting `--resource-path`, causing missing images when building from another working directory.",
    "Editing the generated `.docx` directly instead of updating the Markdown source or `reference.docx`."
  ],
  "checklist": [
    "Versioned `pandoc-defaults.yaml` and `reference.docx` or PDF/HTML template.",
    "Optional Lua filter for custom callouts/page-breaks.",
    "Batch build script or Makefile target with `--extract-media` / `--resource-path` configured.",
    "Verified output PDF/DOCX/Markdown with intact images, tables, and TOC."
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
