#!/usr/bin/env python3
"""Generate design-tokens CSS from a JSON spec.

Converts a structured token specification into CSS custom properties
(--color-primary, --type-scale-h1, --spacing-4, etc.) that the agent can
embed in design-tokens.css and reference in the implementation handoff.

Usage:
    python scripts/generate_tokens.py tokens.json > design-tokens.css
    python scripts/generate_tokens.py tokens.json --out design-tokens.css

tokens.json example:
{
  "colors": {"primary": "#0f172a", "background": "#ffffff"},
  "type_scale": {"h1": "clamp(2rem, 4vw, 3rem)", "body": "clamp(1rem, 1.2vw, 1.125rem)"},
  "spacing": {"4": "1rem", "6": "1.5rem"},
  "radius": {"md": "0.375rem"},
  "motion": {"normal": "200ms ease-out"}
}
"""

import argparse
import json
import sys
from pathlib import Path


def kebab(key):
    return key.replace("_", "-")


def css_value(value):
    return str(value)


def generate(tokens, prefix=""):
    lines = [f":root {{" if not prefix else f":root --{prefix}- {{"] if False else [":root {"]
    if prefix:
        lines[0] = f":root --{prefix}- {{"  # not valid CSS; kept simple below

    lines = [":root {"]
    for category, items in tokens.items():
        if not isinstance(items, dict):
            continue
        for key, value in items.items():
            name = f"--{kebab(category)}-{kebab(key)}"
            lines.append(f"  {name}: {css_value(value)};")
    lines.append("}")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description="Generate CSS design tokens from a JSON spec.")
    parser.add_argument("spec", help="Path to tokens JSON spec")
    parser.add_argument("--out", help="Optional output CSS path (default: stdout)")
    args = parser.parse_args()

    spec_path = Path(args.spec)
    if not spec_path.exists():
        print(f"Spec not found: {args.spec}", file=sys.stderr)
        sys.exit(1)

    tokens = json.loads(spec_path.read_text(encoding="utf-8"))
    css = generate(tokens)

    if args.out:
        Path(args.out).write_text(css, encoding="utf-8")
        print(f"Wrote {args.out}")
    else:
        print(css, end="")


if __name__ == "__main__":
    main()
