# LinkedIn-ready diagram — Commerce and retail category deployment

A light box-and-bullet redraw of the
[category deployment architecture](../../architectures/01-commerce-retail.md#category-deployment-architecture)
for apps #1–16, sharing the same visual language used across the whole
catalog (see `../../mermaid/*/000-category-deployment.svg`), sized for a
LinkedIn image post.

- `000-category-deployment-linkedin.png` / `.svg` — the rendered diagram.
- `specs.json`, `_archviz.py`, `_drawio.py`, `generate.py` — the earlier
  cloud-icon renderer, kept for reference as an alternative style; it is no
  longer what produces the checked-in diagram above.

## Regenerating

```powershell
python ..\..\..\..\scripts\generate_infographic_diagrams.py
```

(Or call `render_category_deployment(...)` from
`scripts/generate_infographic_diagrams.py` directly with this file's output
path — see `scripts/render_mermaid_diagrams.py` for the pattern used across
the catalog.) Edit the `.mmd` source under
`../../mermaid/01-commerce-retail/source/000-category-deployment.mmd` and
re-render rather than hand-editing the generated SVG/PNG.
