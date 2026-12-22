#!/usr/bin/env python3
"""Check a design artifact against the UniDesign gate checklist.

Reads a design artifact (markdown) and reports which gate items (G2–G8) appear
addressed vs. missing, based on keyword heuristics. This is a quick sanity
check, not a substitute for the agent's full gate review.

Usage:
    python scripts/check_design_gates.py artifact.md
    python scripts/check_design_gates.py artifact.md --gates G2,G3,G4
"""

import argparse
import re
import sys
from pathlib import Path

GATES = {
    "G2": {
        "name": "Task clarity",
        "keywords": ["primary task", "call-to-action", "cta", "unmistakable", "above the fold", "what do i do next"],
    },
    "G3": {
        "name": "Accessibility (WCAG 2.2 AA)",
        "keywords": ["contrast", "4.5:1", "3:1", "keyboard", "focus", "aria-label", "alt text", "landmark", "heading hierarchy", "touch target"],
    },
    "G4": {
        "name": "Responsive behavior",
        "keywords": ["breakpoint", "responsive", "horizontal scroll", "200% zoom", "clamp", "mobile", "tablet", "desktop"],
    },
    "G5": {
        "name": "Visual coherence",
        "keywords": ["rationale", "visual language", "ai-looking", "gradient", "glass", "component", "typography", "color"],
    },
    "G6": {
        "name": "Interaction & motion",
        "keywords": ["hover", "active", "disabled", "loading", "focus", "prefers-reduced-motion", "motion", "easing"],
    },
    "G7": {
        "name": "Content quality",
        "keywords": ["placeholder", "assumption", "fact", "claim", "copy", "labeled"],
    },
    "G8": {
        "name": "Implementation feasibility",
        "keywords": ["spec", "token", "stack", "component", "state", "spacing", "color value", "type scale"],
    },
}


def check(text, gates):
    text_lower = text.lower()
    results = {}
    for gate_id, spec in gates.items():
        found = [kw for kw in spec["keywords"] if kw.lower() in text_lower]
        results[gate_id] = {
            "name": spec["name"],
            "found": found,
            "score": len(found),
            "total": len(spec["keywords"]),
        }
    return results


def main():
    parser = argparse.ArgumentParser(description="Check a design artifact against gate checklist.")
    parser.add_argument("artifact", help="Path to design artifact markdown")
    parser.add_argument("--gates", help="Comma-separated gate IDs to check (default: all)")
    args = parser.parse_args()

    path = Path(args.artifact)
    if not path.exists():
        print(f"Artifact not found: {args.artifact}", file=sys.stderr)
        sys.exit(1)

    text = path.read_text(encoding="utf-8")

    gates = GATES
    if args.gates:
        wanted = [g.strip() for g in args.gates.split(",")]
        gates = {g: GATES[g] for g in wanted if g in GATES}

    results = check(text, gates)

    print(f"Gate check for {path.name}\n")
    for gate_id, res in results.items():
        pct = int(100 * res["score"] / res["total"]) if res["total"] else 0
        status = "PASS" if pct >= 60 else "REVIEW"
        print(f"[{status}] {gate_id} — {res['name']} ({pct}%)")
        if res["found"]:
            print(f"      evidence: {', '.join(res['found'])}")
        text_lower = text.lower()
        missing = [kw for kw in GATES[gate_id]["keywords"] if kw.lower() not in text_lower]
        if missing:
            print(f"      consider: {', '.join(missing[:5])}")


if __name__ == "__main__":
    main()
