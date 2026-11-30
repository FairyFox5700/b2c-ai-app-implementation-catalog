# LinkedIn-ready diagram — Commerce and retail category deployment

A cloud-icon redraw of the
[category deployment architecture](../../architectures/01-commerce-retail.md#category-deployment-architecture)
for apps #1–16, using official Azure service icons, rounded zones and a
numbered request flow. Sized and styled for a LinkedIn image post.

- `000-category-deployment-linkedin.png` / `.svg` — the rendered diagram.
- `specs.json` — the declarative node/group/edge spec (source of truth).
- `_archviz.py`, `_drawio.py`, `generate.py` — bundled renderer from the
  [architecture-skill](https://github.com/aniryou/drawing-skills) (vendored here so this
  repo can regenerate the diagram without depending on the skill).

## Regenerating

```powershell
pip install diagrams
python generate.py specs.json . -f all
```

Edit `specs.json` and re-run rather than hand-editing the generated SVG/PNG/`.drawio`.
