#!/usr/bin/env python3
"""Regenerate the 3 Azure overview diagrams per category (system context,
runtime/transaction flow, security/data/operations) in the same light
infographic style, driven from the boilerplate 'Shows ...' sentences in
each docs/architectures/<category>.md file (content is identical across
categories except for the domain-systems noun, confirmed by inspection).
"""
import glob
import os
import re

from infographic_render import render_pipeline
from generate_infographic_diagrams import humanize

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
ARCH_DIR = os.path.join(ROOT, "docs", "architectures")
AZURE_DIR = os.path.join(ROOT, "docs", "diagrams", "azure")

H1_RE = re.compile(r'^#\s+(.+?)\s*$', re.MULTILINE)
STRIP_SUFFIX_RE = re.compile(
    r'\s*(architecture overviews?|assistants?)\s*(\(apps?[^)]*\))?\s*$', re.IGNORECASE
)
STRIP_PARENS_RE = re.compile(r'\s*\(apps?[^)]*\)\s*$', re.IGNORECASE)


def category_title(md_path, slug):
    with open(md_path, encoding="utf-8") as f:
        text = f.read()
    m = H1_RE.search(text)
    title = m.group(1) if m else humanize(slug)
    title = STRIP_PARENS_RE.sub("", title)
    title = STRIP_SUFFIX_RE.sub("", title)
    return title.strip() or humanize(slug)


def main():
    md_files = sorted(
        f for f in glob.glob(os.path.join(ARCH_DIR, "*.md"))
        if os.path.basename(f) != "README.md"
    )
    for md_path in md_files:
        slug = os.path.splitext(os.path.basename(md_path))[0]
        category_label = category_title(md_path, slug)

        # 1. System context
        render_pipeline(
            os.path.join(AZURE_DIR, f"{slug}.png"),
            f"{category_label} \u2014 System Context",
            "Who and what the B2C AI system talks to",
            columns=[
                {"label": "People", "color": "blue",
                 "items": ["Customer", "Human approver"]},
                {"label": "B2C AI System", "color": "purple",
                 "items": ["Conversational orchestration, planning and explanation"]},
                {"label": "Connected Systems", "color": "green",
                 "items": ["Identity provider", "Microsoft Foundry model endpoint",
                           f"{category_label} domain systems"]},
            ],
            width=1200,
        )

        # 2. Runtime and transaction flow
        render_pipeline(
            os.path.join(AZURE_DIR, f"{slug}-runtime.png"),
            f"{category_label} \u2014 Runtime and Transaction Flow",
            "Synchronous ingress, model reasoning and durable async work",
            columns=[
                {"label": "Ingress", "color": "blue",
                 "items": ["Synchronous request ingress"]},
                {"label": "Reasoning & Tools", "color": "purple",
                 "items": ["Structured model reasoning", "Controlled tool calls",
                           "Durable workflow state"]},
                {"label": "Async Completion", "color": "green",
                 "items": ["Asynchronous retry / compensation"]},
            ],
            width=1200,
        )

        # 3. Security, data and operations
        render_pipeline(
            os.path.join(AZURE_DIR, f"{slug}-security-data.png"),
            f"{category_label} \u2014 Security, Data and Operations",
            "Identity, managed authorization and controlled data access apply to every request",
            top_box={
                "label": "Identity & Access",
                "color": "rose",
                "items": ["Identity", "Managed authorization", "Policy and approval gates"],
            },
            columns=[
                {"label": "Grounded Retrieval", "color": "blue",
                 "items": ["Grounded retrieval of current facts"]},
                {"label": "Workflow State", "color": "purple",
                 "items": ["Durable workflow state", "Private network access"]},
                {"label": "Secrets & Telemetry", "color": "green",
                 "items": ["Secrets management", "Redacted telemetry"]},
            ],
            footer_note="Cross-cutting control applies identically across every request",
            width=1200,
        )
        print(f"rendered azure set for {slug}")


if __name__ == "__main__":
    main()
