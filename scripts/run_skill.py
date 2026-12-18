#!/usr/bin/env python3
"""Python runner and input validator for aut-markdown-pandoc-doc-converter."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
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
