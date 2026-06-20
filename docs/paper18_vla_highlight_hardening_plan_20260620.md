# Paper18 VLA Highlight Hardening Plan

Date: 2026-06-20

## Objective

Make `C:/Users/wangz/Downloads/18.pdf` explicitly match the visible VLA-v4
role model's boxed-link behavior while preserving the final 25-page
action-cone violation trigger paper:

- citation links use green one-point boxes;
- internal figure/table/section links use red one-point boxes;
- URL links use green one-point boxes;
- the final PDF is rebuilt, copied to Downloads, visually checked, and leaves
  no local `paper/main.pdf`.

## Plan-Start Evidence

Baseline artifact:

- Canonical PDF: `C:/Users/wangz/Downloads/18.pdf`
- Pages: 25
- Size: 403,595 bytes
- SHA256: `63F7F92A8FDE66E310233FACEB32E24983EC86179251148B5901AA3A1D7074A2`
- Local `paper/main.pdf`: absent
- Repository state: clean against `origin/main`

Baseline link inventory from the current Downloads PDF:

- Link pages: `[(1, 8), (2, 29), (5, 2), (21, 1)]`
- Annotation colors: green = 37, red = 3, cyan = 0
- Border widths: `(0, 0, 1)` for all 40 link annotations

Source finding:

- `paper/main.tex` is the active manuscript source.
- The preamble loads plain `\usepackage{hyperref}` but does not explicitly
  lock `citebordercolor`, `linkbordercolor`, `urlbordercolor`, or
  `pdfborder`.
- The current PDF already has green citation/URL boxes, red internal-reference
  boxes, and no cyan, but the target is to make that behavior explicit and
  reproducible.
- There is no dedicated build script in `scripts/`; use the documented manual
  `pdflatex`, `bibtex`, and repeated `pdflatex` sequence from `paper/`, then
  copy `paper/main.pdf` to Downloads and remove the local PDF.

## Role-Model Target

Install the same explicit hyperref policy as the visible VLA-v4 role model:

```tex
\usepackage{hyperref}
\hypersetup{
  colorlinks=false,
  pdfborder={0 0 1},
  citebordercolor={0 1 0},
  linkbordercolor={1 0 0},
  urlbordercolor={0 1 0}
}
```

## Execution Plan

1. Add the VLA `\hypersetup` block immediately after `\usepackage{hyperref}`
   in `paper/main.tex`.
2. Rebuild manually from `paper/` with `pdflatex`, `bibtex`, and repeated
   `pdflatex` passes.
3. If the log asks for another pass for cross-references, run the final
   canonical pass before recording metadata.
4. Copy the rebuilt `paper/main.pdf` to `C:/Users/wangz/Downloads/18.pdf`.
5. Remove local `paper/main.pdf` after export.
6. Recompute page count, byte size, SHA256, annotation colors, border widths,
   and link pages from the final Downloads PDF.
7. Render every page that contains link annotations into
   `tmp/pdfs/paper18_after`.
8. Visually inspect rendered affected pages:
   - green citation and URL boxes are crisp and aligned;
   - red internal-reference boxes are crisp and aligned;
   - no cyan boxes appear;
   - layout, figures, tables, headers, and page count remain stable.
9. Update README/status/audit/version/validation metadata with the new hash and
   VLA-style boxed-link inventory.
10. Validate build logs, JSON metadata, diff hygiene, final PDF hash, and
    absence of local `paper/main.pdf`.
11. Remove Paper18 temp renders, leaving only the shared role-model render
    directory.
12. Stage only Paper18 source and metadata files, commit, push to `origin/main`,
    and verify a clean repository before moving to Paper17.

## Non-Goals

- Do not alter experiment results, claims, figures, tables, bibliography
  content, or page count.
- Do not add or remove citations, references, or URLs merely to change link
  counts.
- Do not leave intermediate PDFs or render folders behind.

## Completion Evidence

Final artifact after hardening:

- Canonical PDF: `C:/Users/wangz/Downloads/18.pdf`
- Pages: 25
- Size: 403,595 bytes
- SHA256: `4CA675F2CBC3CFF86D9E235395063FFB65FB85F0DDBF85C60F94165A3830B7ED`
- Local `paper/main.pdf`: absent after export

Final link inventory:

- Link pages: `[(1, 8), (2, 29), (5, 2), (21, 1)]`
- Annotation colors: green = 37, red = 3, cyan = 0
- Border widths: `(0, 0, 1)` for all 40 link annotations

Visual check:

- Rendered affected pages 1, 2, 5, and 21 from the final Downloads PDF.
- Spot-checked pages 2 and 5 at high detail.
- Green citation and URL boxes and red internal-reference boxes are crisp and
  aligned; no cyan boxes are visible.
