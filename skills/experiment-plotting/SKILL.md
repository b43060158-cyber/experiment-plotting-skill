---
name: experiment-plotting
description: Create or revise paper-ready experimental result figures from their source scripts and data, especially compact single-column Main Results charts. Apply the user's preferred Times typography, tight title/legend/plot spacing, minimal axes, and vector-first export. Do not use for decorative illustrations or raster-only image editing when source plotting code is available.
license: Apache-2.0
---

# Experiment Plotting

Produce legible manuscript figures by changing the source plotting script and regenerating from the original data. Never redraw or edit the exported raster when the generating code and data can be located.

## Workflow

1. Locate the exact plotting script, input summary/data, and existing output. Verify the plotted subset, denominator, labels, and grouping before changing presentation.
2. Preserve all data and semantics. Make narrowly scoped style/layout edits in the source script.
3. For a single-column Main Results figure, read [references/main-results-style.md](references/main-results-style.md) and use [assets/main-results.mplstyle](assets/main-results.mplstyle) when compatible with the codebase.
4. For grouped bar charts that need a low-saturation blue palette with texture-based series identity, read [references/grouped-bar-texture-style.md](references/grouped-bar-texture-style.md). For exactly three textured bar series, default to dense diagonal `////`, grid `++++`, and crosshatch `xxxx` in that order. Preserve any explicit user palette or hatch choices.
5. Set the source canvas to the final physical display width. Do not create a large figure and rely on LaTeX or a document editor to shrink it to one column.
6. Regenerate both a vector PDF and a 600 DPI PNG. Treat the PDF as the manuscript artifact and PNG as a preview/fallback.
7. Preview near the intended physical column width and check title, legend, tick labels, long model names, clipping, and whitespace. Iterate if anything overlaps or becomes illegible.
8. Report the source script, source data, and final output paths.

## Font and scaling mismatch triage

When two figures appear to use different fonts, verify both the embedded font family and the effective rendered size before changing typography. A correctly embedded 8.5 pt Times title can look like 4.6 pt if a 6.4-inch PDF is shrunk to a 3.5-inch column.

- Use `pdffonts` to verify the embedded regular and bold font faces.
- Use `pdfinfo` to inspect the PDF page size. Convert points to inches with `inches = points / 72`.
- Compute `scale = target_width / source_width` and `effective_font_size = configured_font_size * scale`.
- Render comparison PDFs at the same physical density, such as 150 DPI. A 3.5-inch-wide figure should be about 525 px wide at 150 DPI.

For the complete radar-chart diagnosis and source-level repair, read [references/single-column-scaling-case.md](references/single-column-scaling-case.md).

## Main Results defaults

- Target a real 3.5-inch single-column width. Use 3.5 × 2.6 inches for compact Cartesian charts and adapt only the height for radial charts, multi-row legends, or other compositions that genuinely need it.
- Use Times New Roman with Times and STIXGeneral fallbacks. Use explicit `bold`, not `semibold`, to avoid font-weight fallback warnings.
- Typography hierarchy: title 8.5 pt bold; axis title 7.5 pt; y ticks 6.5 pt; x ticks and legend 6.2 pt.
- Keep the title, legend, and plotting area compact: title near `y=0.985`, legend immediately below it, and minimal top padding. Preserve a small visual gap and never allow overlap.
- Hide the top and right spines. Use 0.6 pt left/bottom spines and subtle dashed horizontal grid lines.
- Default to no in-bar percentage labels. If the user explicitly requests them, only place labels where they fit inside the segment; omit labels for small segments instead of moving them outside the bars.
- Keep the current accepted blue severity palette for three harm-score buckets unless the user requests another palette: `#5278B8`, `#6BAED6`, `#DCE6F1`.
- Embed TrueType fonts in PDF (`pdf.fonttype = 42`, `ps.fonttype = 42`).
- Preserve the intended PDF MediaBox. Avoid `bbox_inches="tight"` when it changes the physical page size; use explicit subplot margins instead.

Adapt dimensions and typography for double-column or multi-panel figures rather than applying these single-column numbers blindly.
