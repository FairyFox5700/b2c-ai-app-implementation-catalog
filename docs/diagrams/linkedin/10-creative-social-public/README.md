# LinkedIn-ready diagrams — Creative, social, safety and public services

Simplified, social-media-friendly request-flow visuals for apps **#94–107**
(see [docs/architectures/10-creative-social-public.md](../../architectures/10-creative-social-public.md)
for the full architecture guides).

Each PNG shows one app's reference architecture flow as a clean, numbered,
left-to-right diagram sized for LinkedIn image posts (1200×675px), colour-coded
to match the catalog's [application request-flow color key](../../architectures/README.md#application-request-flow-color-key):

- **Teal** — channel / edge
- **Green** — agent / orchestration
- **Amber** — controlled tool
- **Violet** — data
- **Blue** — application backend
- **Gray** — external dependency
- **Red** — control plane / safety

## Regenerating

```powershell
pip install matplotlib
python render.py
```

`apps.json` holds the per-app title, purpose and stage list (label + colour kind) used to
generate each diagram; edit it and re-run `render.py` to update the set — do not hand-edit the PNGs.
