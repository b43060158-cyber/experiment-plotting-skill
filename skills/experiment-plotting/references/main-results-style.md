# Main Results single-column style

Use this reference for manuscript figures intended to occupy one column.

## Canvas and typography

| Element | Setting |
|---|---|
| Figure | 3.5 in wide; 2.6 in high for compact Cartesian charts |
| Font family | Times New Roman; fallback Times, STIXGeneral |
| Title | 8.5 pt, bold |
| Axis title | 7.5 pt, regular |
| Y ticks | 6.5 pt, regular |
| X ticks | 6.2 pt, regular, rotate only as needed |
| Legend | 6.2 pt, regular, frameless |
| PNG | 600 DPI |
| PDF | Vector, Type 42 embedded fonts |

Use `bold` explicitly. Matplotlib may map `semibold` to bold for Times New Roman and emit warnings.

Treat 3.5 inches as the final physical width, not merely an aspect-ratio hint. Adapt the height when a radar chart or multi-row legend needs more room, but do not start from a large canvas and shrink it at inclusion time. For a worked failure and repair, read [single-column-scaling-case.md](single-column-scaling-case.md).

## Compact header layout

The desired order is title → legend → plot, with no large blank region:

```python
fig.suptitle(title, y=0.985, fontsize=8.5, fontweight="bold")
ax.legend(
    ncol=3,
    loc="lower center",
    bbox_to_anchor=(0.5, 1.03),
    fontsize=6.2,
    handlelength=1.3,
    handletextpad=0.45,
    columnspacing=0.9,
    borderaxespad=0.2,
    frameon=False,
)
fig.tight_layout(rect=(0, 0, 1, 0.99), pad=0.2)
```

Treat these values as the accepted starting point, then visually inspect the rendered figure. Reduce whitespace without clipping the title or allowing the legend to touch the bars.

## Axes and grid

```python
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.spines["left"].set_linewidth(0.6)
ax.spines["bottom"].set_linewidth(0.6)
ax.grid(axis="y", linestyle="--", alpha=0.28, linewidth=0.45)
```

For three stacked severity buckets, use bar edges `#777777` at 0.45 pt and the palette `#5278B8`, `#6BAED6`, `#DCE6F1`.

## Percentage labels

The default Main Results version has no percentages inside the bars. The caption or accompanying table carries exact values.

If percentages are explicitly requested:

- use at most 6.2 pt bold text;
- keep labels inside their segment;
- omit labels that do not fit, particularly segments below 5%;
- do not place overflow labels above the bars unless the user explicitly asks for that treatment.

## Export and verification

```python
fig.savefig(pdf_path)
fig.savefig(png_path, dpi=600)
```

Insert the PDF at `\columnwidth` without additional downscaling. Verify that the PDF contains embedded fonts and preview the PNG at roughly 700 px width before delivery.

When exact physical dimensions matter, do not use `bbox_inches="tight"`: it can rewrite the PDF MediaBox and silently change the source width. Control whitespace with `fig.subplots_adjust(...)` or a carefully bounded `tight_layout(...)`, then confirm the final page size with `pdfinfo`.
