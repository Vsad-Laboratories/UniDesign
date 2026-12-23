# UniDesign

A universal design-engineering skill for designing and building production-grade websites and interfaces across
industries. It builds real, animated, functional applications by default — not static HTML mockups.

**When to activate:** When an AI agent needs to design a new UI, critique an existing design, plan a website, or
implement a high-quality interface for any industry or product type.

## What v4 provides

- **Real stack by default** — React + Vite + TypeScript + Tailwind CSS + `motion` (Framer Motion). Next.js for
  content/full-stack sites. Static HTML/CSS only when explicitly requested.
- **Mandatory craft bar** — deliberate art direction, entrance choreography, scroll reveals, hover/press feedback,
  view transitions, spring/cubic-bezier easing, and working interactive logic (state, forms, validation, modals,
  loading/empty/error states). No dead buttons, no `href="#"`, no flat static pages.
- **Variants in chat → one DESIGN.md** — the agent suggests 3 distinct directions in chat, you select one, and only
  the selected direction becomes a single professional, editable `DESIGN.md`. No abandoned variant `.md` files.
- **Minimal questioning** — sensible defaults are inferred and stated plainly; questions only when a real choice
  blocks progress, asked in direct plain words.
- **Codified rules and gates** — 12 rules (R1–R12) and 8 must-pass gates (G1–G8): accessibility (WCAG 2.2 AA),
  responsiveness, task clarity, visual craft, motion/functional logic, content integrity, feasibility.
- **Adaptive flow** — skip non-material phases for small tasks, run the full cycle for full sites.
- **Verification gate** — build must pass, primary interactions tested, desktop and mobile widths checked.
- **`Test <topic>` entry point** — builds a complete, polished website example in a real framework for any topic.
- **User-provided specification entry point** — your instructions are the authoritative brief.

## Skill files

| File | Purpose |
|------|---------|
| `SKILL.md` | Rules, quality bar, variant selection, workflow, defaults, entry points |
| `references/gate-checklist.md` | Gates G1–G8 including craft, motion, and functional logic |
| `references/agent-teaching-guide.md` | Worked examples and self-correction loop |
| `references/industry-playbooks.md` | Industry-specific visual and interaction guidance |
| `references/asset-generation.md` | Tokens, SVG icons, palettes, Figma-ready specs |
| `references/curated-references.md` | Curated design-system and accessibility references |
| `references/code-principles.md` | Stack selection and implementation standards |
| `references/quality-assurance.md` | Final quality checks and sign-off |
| `references/accessibility-and-inclusive-design.md` | WCAG 2.2 AA guidance |
| `references/interaction-and-motion.md` | Interaction states, motion choreography, reduced motion |
| `references/responsive-layouts.md` | Breakpoints, grid, reflow |
| `references/design-systems-and-components.md` | Component consistency |
| `templates/design-brief.md` | Brief + assumptions log |
| `templates/variant-picker.md` | In-chat direction suggestions + selection record |
| `templates/continuation-decision.md` | Stack confirmation and handoff |
| `scripts/*.py` | Token generation, gate heuristics, reference/link utilities |

## Usage

```
Use this skill to design and build a website for [industry/product]
```
```
Test [topic]
```
```
Use this skill to redesign [existing UI] with [your requirements]
```

Examples: `Test a local bakery ordering page`, `Test a fintech expense dashboard`,
`Use this skill to design a clinic appointment system with booking, reschedule, and cancel flows`.

### Note

On Gate G1, you can see the brief and discovery. To let the agent continue, reply:

```
Passed.
```

Or respond with your own thinking.

## Installation

### Via `npx skills add` (recommended)

```bash
npx skills add https://github.com/Vsad-Laboratories/UniDesign --skill UniDesign
```

Files are available at `~/.agents/skills/UniDesign/`.

### Manual installation

```bash
git clone https://github.com/Vsad-Laboratories/UniDesign.git
mv UniDesign ~/.agents/skills/
```

## Validation & checks

This is a markdown-based skill; there is no build step or test suite for the skill itself. Before publishing, verify:

- All `references/` and `templates/` links in `SKILL.md` resolve to existing files.
- External links in `references/curated-references.md` are reachable — run
  `python scripts/validate_links.py references/curated-references.md`.
- No placeholder claims, invented metrics, or fabricated links remain.
- For generated projects: `npm run build` succeeds and verified in the browser at desktop and mobile widths.

Script dependencies: `requests`, `beautifulsoup4` — install with `pip install requests beautifulsoup4`.

## License

MIT. See `LICENSE`.
