# Single-column scaling case: matching a radar chart to a bar chart

Use this case when a manuscript figure appears to have a different font from a neighboring figure even though the plotting code requests the same family and point sizes.

## Symptom

A stacked bar chart and a category-wise radar chart were placed in the same manuscript column. Both PDFs embedded Times New Roman, and both configured an 8.5 pt bold title, yet the radar title, labels, and legend appeared roughly half the size of the bar chart.

Changing `font.family` again did not address the mismatch because the font family was already correct.

## Diagnose the physical scale before changing typography

Inspect both PDF files:

```bash
pdfinfo bar-chart.pdf | rg 'Page size'
pdffonts bar-chart.pdf

pdfinfo radar-chart.pdf | rg 'Page size'
pdffonts radar-chart.pdf
```

The observed page widths were:

- bar chart: `252 pt = 3.5 in`;
- radar chart: `461.71 pt = 6.41 in`.

Both files embedded the same faces:

- `TimesNewRomanPSMT` for regular text;
- `TimesNewRomanPS-BoldMT` for bold text.

When the 6.41-inch radar chart was included at a 3.5-inch column width, the document applied approximately:

```text
scale = 3.5 / 6.41 = 0.546
effective title = 8.5 pt * 0.546 = 4.64 pt
effective labels = 6.2 pt * 0.546 = 3.39 pt
```

The apparent font mismatch was therefore a physical scaling mismatch.

## Source-level repair

Generate the radar chart at its final single-column width. Keep the 3.5-inch width invariant and adapt only the height needed by the radial plot and two-row legend:

```python
plt.rcParams.update(
    {
        "font.family": "serif",
        "font.serif": ["Times New Roman", "Times", "STIXGeneral"],
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    }
)

fig, ax = plt.subplots(
    figsize=(3.5, 3.55),
    subplot_kw={"projection": "polar"},
)

fig.suptitle(title, y=0.992, fontsize=8.5, fontweight="bold")
ax.tick_params(axis="x", labelsize=6.2, pad=2)
ax.tick_params(axis="y", labelsize=6.5)
ax.legend(
    ncol=3,
    loc="upper center",
    bbox_to_anchor=(0.5, -0.09),
    fontsize=6.2,
    handlelength=1.3,
    handletextpad=0.45,
    columnspacing=0.9,
    frameon=False,
)

fig.subplots_adjust(left=0.10, right=0.90, top=0.88, bottom=0.20)
fig.savefig(pdf_path)
fig.savefig(png_path, dpi=600)
```

Do not add `bbox_inches="tight"` when the PDF must retain an exact 3.5-inch MediaBox. It can crop the page to the artists' bounding box and change the physical width. Use explicit subplot margins to remove whitespace while preserving the intended canvas.

The repaired radar PDF measured `252 × 255.6 pt`, or `3.5 × 3.55 in`, so its configured point sizes remained unchanged when placed in a 3.5-inch column.

## Compare at the same physical density

Render both PDFs at a fixed DPI instead of comparing arbitrary screenshots:

```bash
pdftoppm -f 1 -singlefile -png -r 150 bar-chart.pdf /tmp/bar
pdftoppm -f 1 -singlefile -png -r 150 radar-chart.pdf /tmp/radar
```

At 150 DPI, each 3.5-inch-wide output should be approximately `525 px` wide. Compare the title, tick labels, model names, and legend at that common physical scale.

## Verification checklist

1. `pdfinfo` reports the intended final page width, normally `252 pt` for a 3.5-inch column.
2. `pdffonts` reports the intended regular and bold font faces as embedded.
3. Configured title, tick, and legend sizes match the neighboring figure.
4. A same-DPI preview shows comparable text size and weight.
5. Long labels and the full legend remain inside the fixed page.
6. The vector PDF is the manuscript artifact; the 600 DPI PNG is only the preview or fallback.

The exact radar height and margins are example-specific. Preserve the final column width and typography hierarchy, then tune height and margins only enough to avoid clipping and excess whitespace.
