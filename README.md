# Experiment Plotting Skill

[![skills.sh](https://skills.sh/b/b43060158-cyber/experiment-plotting-skill)](https://skills.sh/b43060158-cyber/experiment-plotting-skill/experiment-plotting)

An open Agent Skill for creating and revising publication-ready experimental figures from source plotting code and original data.

It is intentionally opinionated about the details that are easy to miss in paper figures: final physical size, effective font size after document scaling, compact title/legend spacing, vector export, embedded fonts, and same-DPI visual verification.

![Example single-column Main Results figure](examples/main-results.png)

## What it does

- Revises the source plotting script instead of editing exported raster images.
- Targets a real 3.5-inch single-column canvas for compact paper figures.
- Produces vector PDF and 600 DPI PNG outputs.
- Checks PDF page size and embedded fonts before delivery.
- Includes a restrained Main Results style and a grayscale-friendly textured grouped-bar style.
- Diagnoses apparent font mismatches caused by document downscaling.

The skill is optimized for Matplotlib-based workflows but its sizing and verification principles apply to other plotting systems.

## Install

### skills.sh CLI

```bash
npx skills add b43060158-cyber/experiment-plotting-skill
```

### GitHub CLI for Codex

Install for the current project:

```bash
gh skill install b43060158-cyber/experiment-plotting-skill experiment-plotting --agent codex --scope project
```

Install for all projects for the current user:

```bash
gh skill install b43060158-cyber/experiment-plotting-skill experiment-plotting --agent codex --scope user
```

### Manual installation

Copy `skills/experiment-plotting` into a skill directory supported by your agent. For Codex, use `.agents/skills/` for a project or `~/.agents/skills/` for the current user.

Start a new agent session after installation.

## Example prompts

```text
Use $experiment-plotting to turn this Matplotlib results chart into a compact single-column paper figure. Keep the data unchanged and export PDF and PNG.
```

```text
These two PDF figures use the same font settings but look different in the paper. Diagnose their physical scaling and repair the plotting source.
```

```text
Restyle this three-series grouped bar chart for grayscale printing with a restrained blue palette and distinct hatch textures.
```

## Runtime expectations

- Access to the source plotting script and original data.
- Python 3 and Matplotlib for the bundled `.mplstyle` asset and examples.
- Poppler tools (`pdfinfo`, `pdffonts`, and optionally `pdftoppm`) are recommended for PDF verification.
- Times New Roman is optional. The skill falls back to Times and STIXGeneral when it is unavailable; users should verify the actual embedded font on the target system.

No bundled script executes automatically, and the skill does not require network access, credentials, or an MCP server.

## Repository layout

```text
skills/experiment-plotting/
├── SKILL.md
├── agents/openai.yaml
├── assets/main-results.mplstyle
└── references/
```

The root `plugin.json` packages the same skill as a portable skills-only plugin for ChatGPT and Codex.

## Design principles

1. Preserve data and semantics.
2. Edit the generating source, not a raster export.
3. Set the canvas to its final physical display width.
4. Prefer vector manuscript artifacts.
5. Verify the rendered result at a consistent physical density.
6. Treat the bundled visual defaults as starting points and preserve explicit user choices.

## Contributing

Issues and focused pull requests are welcome. Changes should improve a reproducible plotting decision, verification step, or reusable style without turning one paper's preference into a universal rule.

When changing the skill, test direct triggers, indirect triggers, incomplete requests, non-triggers, and at least one real figure regeneration.

## License

Apache License 2.0. See [LICENSE](LICENSE).
