# Low-saturation grouped-bar texture style

Use this example when a grouped bar chart should remain distinguishable in grayscale while retaining a restrained, cool-blue manuscript palette. Treat it as a selectable style, not a universal default, and preserve any palette or hatch patterns explicitly requested by the user.

## Three-series default

For a grouped bar chart with exactly three textured series, use this order unless the user explicitly requests a different mapping:

1. dense forward diagonal: `////`;
2. dense grid: `++++`;
3. dense crosshatch: `xxxx`.

Keep all three at four-character density and `hatch.linewidth = 0.6`. Do not substitute sparse one- or two-character hatches during ordinary regeneration.

## Palette and textures

Select as many entries as the chart needs, in order. Repeating each hatch character four times produces the dense manuscript texture shown in the reference style; reduce the repetition only when the final physical bar width is unusually narrow.

| Series slot | Fill | Hatch |
|---|---|---|
| 1 | `#DEEFF6` | `////` |
| 2 | `#B6DDEE` | `++++` |
| 3 | `#D4EBF2` | `xxxx` |
| 4 | `#D4EBF2` | `----` |
| 5 | `#D1E5F2` | `\\\\` |

Use `hatch.linewidth = 0.6`, light-gray texture strokes, and a thin near-black outline. Keep the repeated hatch count consistent across series so the visual weight remains balanced.

## Two-pass rendering

Matplotlib normally couples hatch color to patch edge color. Use two coincident bars when the desired result is a light hatch with a dark outline: the first pass draws fill and texture, and the second pass draws only the outline.

```python
plt.rcParams["hatch.linewidth"] = 0.6

fills = ("#DEEFF6", "#B6DDEE", "#D4EBF2")
hatches = ("/" * 4, "+" * 4, "x" * 4)
hatch_color = "#B8C3C9"
outline_color = "#202124"

for offset, values, fill, hatch in zip(offsets, series_values, fills, hatches):
    ax.bar(
        x + offset,
        values,
        width=width,
        color=fill,
        hatch=hatch,
        edgecolor=hatch_color,
        linewidth=0.45,
        zorder=3,
    )
    ax.bar(
        x + offset,
        values,
        width=width,
        facecolor="none",
        edgecolor=outline_color,
        linewidth=0.65,
        zorder=4,
    )
```

Build legend swatches from the same fill/hatch layer and outline layer. Overlay the two patches with `HandlerTuple(ndivide=1, pad=0.0)` so the legend accurately reflects the bars.

At the final physical display width, verify that every hatch remains visible, the dark outline does not dominate the pale fills, and adjacent series are distinguishable without color.
