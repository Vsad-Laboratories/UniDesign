#!/usr/bin/env python3
"""Check a design artifact (DESIGN.md) against the UniDesign gate checklist G2–G9.

Reports keyword coverage and flags concrete anti-slop violations. This is a fast
sanity check, not a substitute for the agent's full gate review.

Usage:
    python scripts/check_design_gates.py DESIGN.md
    python scripts/check_design_gates.py DESIGN.md --gates G2,G5,G9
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
        "name": "Visual coherence and craft",
        "keywords": ["rationale", "visual language", "composition", "focal point", "typography", "color roles", "negative space", "bespoke motif"],
    },
    "G6": {
        "name": "Interaction, motion, and functional logic",
        "keywords": ["hover", "active", "disabled", "loading", "focus", "prefers-reduced-motion", "motion", "easing", "stagger", "animatepresence", "validation", "empty state"],
    },
    "G7": {
        "name": "Content quality",
        "keywords": ["placeholder", "assumption", "fact", "claim", "copy", "labeled"],
    },
    "G8": {
        "name": "Implementation feasibility",
        "keywords": ["design.md", "token", "stack", "component", "state", "spacing", "color value", "type scale", "build"],
    },
    "G9": {
        "name": "Anti-slop & next-generation craft",
        "keywords": ["no neon", "no grid", "no glass", "no gradient text", "no fake", "subject-derived", "focal point", "asymmetric", "signature moment"],
    },
}

# Patterns that indicate a banned AI-slop pattern in the design itself.
# A mention inside an explicit prohibition ("no neons", "avoid gradients") is allowed.
SLOP_PATTERNS = [
    ("neon accent", r"\bneon\b(?!\s*(?:accent\s*)?(?:ban|free|avoid|no\b))"),
    ("purple-blue / mesh gradient", r"\b(?:purple[- ]to[- ]blue|mesh gradient|rainbow text|gradient text|gradient button|linear-gradient)\b"),
    ("glassmorphism", r"\b(?:glassmorphism|frosted glass|backdrop-filter)\b"),
    ("glow shadow", r"\b(?:glow(?:ing)?\s+(?:border|shadow|accent)|neon glow)\b"),
    ("grid background", r"\b(?:dotted grid|graph[- ]paper|blueprint grid|grid background)\b"),
    ("slop vocabulary", r"\b(?:revolutionary|next[- ]gen|seamless|cutting[- ]edge|supercharge|game[- ]changing|effortlessly|elevate your)\b"),
    ("fake social proof", r"\b(?:fake (?:logos?|testimonials?|metrics?|customer counts?|awards?)|trusted by \d|lorem ipsum)\b"),
    ("scroll-jacking", r"\bscroll[- ]jacking\b"),
]

NEGATION_PREFIX = re.compile(r"(?:no|avoid|never|without|ban(?:ned)?|prohibit(?:ed)?|reject|not|zero)\s+(?:\w+\s+){0,3}$", re.I)


def find_slop_violations(text):
    """Return (label, line_number, line_text) for actual slop occurrences, not negated mentions."""
    violations = []
    for idx, line in enumerate(text.splitlines(), 1):
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            # Headings that name banned patterns are fine (e.g. "## Banned color tropes")
            continue
        if re.search(r"\b(?:no |avoid |never |without |ban|prohibit|reject|instead of|replace with|hard ban)\b", stripped, re.I):
            continue
        for label, pattern in SLOP_PATTERNS:
            match = re.search(pattern, stripped, re.I)
            if match:
                prefix = stripped[:match.start()]
                if NEGATION_PREFIX.search(prefix):
                    continue
                violations.append((label, idx, stripped[:100]))
    return violations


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
    parser = argparse.ArgumentParser(description="Check a DESIGN.md artifact against gates G2–G9.")
    parser.add_argument("artifact", help="Path to design artifact markdown")
    parser.add_argument("--gates", help="Comma-separated gate IDs to check (default: all)")
    args = parser.parse_args()

    path = Path(args.artifact)
    if not path.exists():
        print(f"Artifact not found: {args.artifact}", file=sys.stderr)
        sys.exit(1)

    text = path.read_text(encoding="utf-8")
    text_lower = text.lower()

    gates = GATES
    if args.gates:
        wanted = [g.strip() for g in args.gates.split(",")]
        gates = {g: GATES[g] for g in wanted if g in GATES}

    results = check(text, gates)
    violations = find_slop_violations(text)
    failed = []

    print(f"Gate check for {path.name}\n")
    for gate_id, res in results.items():
        pct = int(100 * res["score"] / res["total"]) if res["total"] else 0
        status = "PASS" if pct >= 60 else "REVIEW"
        if status == "REVIEW":
            failed.append(gate_id)
        print(f"[{status}] {gate_id} — {res['name']} ({pct}%)")
        if res["found"]:
            print(f"      evidence: {', '.join(res['found'])}")
        missing = [kw for kw in GATES[gate_id]["keywords"] if kw.lower() not in text_lower]
        if missing:
            print(f"      consider: {', '.join(missing[:5])}")

    print()
    if violations:
        failed.append("G9")
        print("[FAIL] G9 — Anti-slop violations detected:")
        for label, line_no, line_text in violations:
            print(f"      L{line_no} ({label}): {line_text}")
    else:
        print("[PASS] G9 — No anti-slop violations detected")

    expected_sections = [
        "direction & rationale", "product & task model", "color system", "typography",
        "spacing & layout", "composition map", "motion system", "components & states",
        "functional logic", "content & voice", "accessibility & responsive", "implementation plan",
    ]
    missing_sections = [s for s in expected_sections if s not in text_lower]
    if missing_sections:
        failed.append("G8")
        print(f"[FAIL] G8 — Missing DESIGN.md sections: {', '.join(missing_sections)}")
    else:
        lines = len(text.splitlines())
        print(f"[PASS] G8 — All 12 DESIGN.md sections present ({lines} lines)")

    print("\nRESULT:", "PASS" if not failed else f"REVIEW NEEDED ({', '.join(sorted(set(failed)))})")
    if failed:
        sys.exit(2)


if __name__ == "__main__":
    main()
