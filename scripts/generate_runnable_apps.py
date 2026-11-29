#!/usr/bin/env python
"""Generate 107 independently runnable app profiles from architecture docs."""

from __future__ import annotations

import json
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCH = ROOT / "docs" / "architectures"
DIAGRAMS = ROOT / "docs" / "diagrams" / "mermaid"
APPS = ROOT / "apps"

APP_HEADING = re.compile(r"^## (\d+)\. (.+)$", re.M)
PURPOSE = re.compile(r"(?:\*\*Purpose and user journey[.:]?\*\*|### Purpose and user journey)\s*\n?(.+?)(?=\n\n|\n###|\n\*\*)", re.S | re.I)
FLOW = re.compile(r"(?:\*\*Reference architecture[.:]?\*\*|### Reference architecture)\s*\n?(`[^`\n]+`|[^\n]+)", re.I)
TRANSACTIONAL = (
    "cart", "checkout", "order", "booking", "reservation", "refund", "return",
    "subscription", "loyalty", "appointment", "ticket", "claim", "payment",
    "reminder", "schedule", "message", "complaint", "smart-home", "device-setup",
)


def anchor(name: str) -> str:
    value = name.lower().replace("&", "and")
    value = re.sub(r"[^a-z0-9\s-]", "", value)
    return re.sub(r"[\s-]+", "-", value).strip("-")


def split_flow(value: str) -> list[str]:
    value = value.strip().strip("`").replace("→", "->").replace("<-", "->")
    parts = [re.sub(r"[\[\]()]", "", item).strip() for item in re.split(r"\s*->\s*", value)]
    return [item for item in parts if item]


def tools_from_flow(flow: list[str]) -> list[str]:
    candidates: list[str] = []
    for layer in flow[1:-1] or flow:
        for item in layer.split("|"):
            cleaned = item.strip()
            if cleaned and cleaned.lower() not in {"agent", "orchestrator", "app", "api gateway"}:
                candidates.append(cleaned)
    unique = []
    for candidate in candidates:
        if candidate not in unique:
            unique.append(candidate)
    return unique[:6] or ["domain knowledge lookup"]


def find_diagram(category: str, app_id: int) -> tuple[Path, Path, str]:
    source_dir = DIAGRAMS / category / "source"
    matches = list(source_dir.glob(f"{app_id:03d}-*.mmd"))
    if len(matches) != 1:
        raise RuntimeError(f"Expected one Mermaid source for app {app_id}, found {len(matches)}")
    source = matches[0]
    svg = source.parent.parent / f"{source.stem}.svg"
    if not svg.exists():
        raise RuntimeError(f"Missing rendered diagram: {svg}")
    return svg, source, source.stem


def app_readme(profile: dict, app_folder: Path) -> str:
    diagram_rel = Path("..") / ".." / profile["diagramPath"]
    source_rel = Path("..") / ".." / profile["diagramSourcePath"]
    docs_rel = Path("..") / ".." / profile["documentationPath"].split("#", 1)[0]
    return f'''# {profile["id"]}. {profile["name"]}

{profile["purpose"]}

![{profile["name"]} architecture]({diagram_rel.as_posix()})

## Run locally

From this directory:

```bash
dotnet run --project ../../src/B2CAppHost/B2CAppHost.csproj -- --profile app.json
```

Open the printed local URL. The web application exposes:

- an interactive request form;
- an approval checkbox for consequential actions;
- the application-specific architecture diagram;
- the eight-stage execution trace;
- `GET /api/profile` and `POST /api/run` JSON endpoints.

## How it works

1. Authenticate and validate the request.
2. Load minimal trusted context and workflow state.
3. Build a structured proposal using only the tools in `app.json`.
4. Ground decisions using current data and typed tools.
5. Apply deterministic policy and schema validation.
6. Pause state-changing actions for explicit approval.
7. Execute with idempotency, timeout and bounded retries.
8. Persist the outcome and emit redacted audit/evaluation events.

**Configured flow:** `{" -> ".join(profile["flow"])}`

**Configured tools:** {", ".join(profile["tools"])}

## Files and deeper documentation

- [Editable Mermaid source]({source_rel.as_posix()})
- [Complete architecture explanation]({docs_rel.as_posix()}#{anchor(profile["name"])})
- `app.json` — independently runnable application profile
- `../../src/B2CAppHost` — shared local web host
- `../../src/B2CAppKit` — tested workflow engine

The default host runs in deterministic demo mode and does not call live providers. Replace the planner and tool adapters with Foundry, Agent Framework, MCP, OpenAPI or domain APIs for a production implementation.
'''


def main() -> None:
    if APPS.exists():
        shutil.rmtree(APPS)
    APPS.mkdir(parents=True)
    profiles = []
    for doc in sorted(ARCH.glob("[0-9][0-9]-*.md")):
        category = doc.stem
        text = doc.read_text(encoding="utf-8")
        matches = list(APP_HEADING.finditer(text))
        for index, match in enumerate(matches):
            app_id = int(match.group(1))
            name = match.group(2).strip()
            end = matches[index + 1].start() if index + 1 < len(matches) else len(text)
            block = text[match.end():end]
            purpose_match = PURPOSE.search(block)
            flow_match = FLOW.search(block)
            if not purpose_match or not flow_match:
                raise RuntimeError(f"Could not parse app {app_id} from {doc}")
            purpose = re.sub(r"\s+", " ", purpose_match.group(1)).strip()
            flow = split_flow(flow_match.group(1))
            diagram, source, diagram_stem = find_diagram(category, app_id)
            slug = diagram_stem
            requires_approval = any(word in slug for word in TRANSACTIONAL)
            profile = {
                "id": app_id,
                "slug": slug,
                "name": name,
                "category": category,
                "purpose": purpose,
                "flow": flow,
                "tools": tools_from_flow(flow),
                "requiresApproval": requires_approval,
                "diagramPath": diagram.relative_to(ROOT).as_posix(),
                "diagramSourcePath": source.relative_to(ROOT).as_posix(),
                "documentationPath": f"{doc.relative_to(ROOT).as_posix()}#{anchor(name)}",
                "sampleRequest": f"Demonstrate the main workflow for {name.lower()}",
            }
            app_folder = APPS / slug
            app_folder.mkdir()
            (app_folder / "app.json").write_text(json.dumps(profile, indent=2) + "\n", encoding="utf-8")
            (app_folder / "README.md").write_text(app_readme(profile, app_folder), encoding="utf-8", newline="\n")
            profiles.append(profile)

    profiles.sort(key=lambda item: item["id"])
    if [profile["id"] for profile in profiles] != list(range(1, 108)):
        raise RuntimeError("Generated application IDs are incomplete")
    (APPS / "catalog.json").write_text(json.dumps(profiles, indent=2) + "\n", encoding="utf-8")
    index = [
        "# 107 runnable B2C AI application profiles",
        "",
        "Each folder is an independently runnable local web application backed by the shared tested host. The profile changes the purpose, flow, tools, approval behavior, diagram and explanation while the host consistently applies validation, grounding, policy, approval, idempotency and audit stages.",
        "",
        "## Run any application",
        "",
        "```bash",
        "cd apps/001-personal-shopping-assistant",
        "dotnet run --project ../../src/B2CAppHost/B2CAppHost.csproj -- --profile app.json",
        "```",
        "",
        "## Applications",
        "",
    ]
    current_category = None
    for profile in profiles:
        if profile["category"] != current_category:
            current_category = profile["category"]
            index.extend([f'### {current_category.split("-", 1)[1].replace("-", " ").title()}', ""])
        index.append(f'- [{profile["id"]:03d} — {profile["name"]}]({profile["slug"]}/README.md)')
    index.extend([
        "",
        "## Implementation boundary",
        "",
        "These applications run without API keys in deterministic demo mode. They execute the real policy/approval/audit workflow but use generated domain profiles rather than live provider calls. For production, replace `IAgentPlanner` and domain tool adapters with Microsoft Foundry, Agent Framework, MCP, OpenAPI or application APIs.",
        "",
    ])
    (APPS / "README.md").write_text("\n".join(index), encoding="utf-8", newline="\n")

    diagram_index = [
        "# Mermaid application diagrams",
        "",
        "Every application diagram has a matching runnable .NET prototype, editable Mermaid source and comprehensive architecture explanation.",
        "",
        "- [Browse all 107 runnable applications](../../../apps/README.md)",
        "- [Read the architecture guide](../../architectures/README.md)",
        "",
        "## Categories",
        "",
    ]
    grouped: dict[str, list[dict]] = {}
    for profile in profiles:
        grouped.setdefault(profile["category"], []).append(profile)
    for category, category_profiles in grouped.items():
        title = category.split("-", 1)[1].replace("-", " ").title()
        diagram_index.append(f'- [{title}]({category}/README.md) — {len(category_profiles)} applications')
        category_lines = [
            f"# {title} diagrams and runnable applications",
            "",
            "Each row connects the rendered architecture diagram to editable Mermaid source, a runnable local application and its detailed explanation.",
            "",
            "| # | Application | Diagram | Mermaid source | Run and understand |",
            "|---:|---|---|---|---|",
        ]
        for profile in category_profiles:
            stem = profile["slug"]
            category_lines.append(
                f'| {profile["id"]} | {profile["name"]} | [SVG]({stem}.svg) | '
                f'[`.mmd`](source/{stem}.mmd) | [Runnable app](../../../../apps/{stem}/README.md) |'
            )
        category_lines.append("")
        (DIAGRAMS / category / "README.md").write_text("\n".join(category_lines), encoding="utf-8", newline="\n")
    diagram_index.append("")
    (DIAGRAMS / "README.md").write_text("\n".join(diagram_index), encoding="utf-8", newline="\n")
    print(f"Generated {len(profiles)} runnable application profiles")


if __name__ == "__main__":
    main()
