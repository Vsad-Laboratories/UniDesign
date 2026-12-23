# UniDesign

A universal design-engineering skill for building next-generation interfaces with studio-level craft — not AI slop,
not static HTML mockups, not generic card grids.

**When to activate:** When an AI agent needs to design a new UI, critique an existing design, plan a website, or
implement a high-quality interface for any industry or product type.

## What v5 provides

- **Hard anti-slop rules** — no neons, no grids everywhere, no glassmorphism/glow/gradient clichés, no fake social
  proof, no hype vocabulary, no animation spam. Enforced by Gate G9 and `scripts/check_design_gates.py`.
- **Next-generation craft system** — asymmetric composition, one focal point per screen, expressive typography,
  subject-derived three-role color system, hairline depth, one bespoke product motif, four-layer motion choreography.
- **One-line → 100+ line spec autopilot** — a single line expands automatically into a 12-section `DESIGN.md`
  (100–160 lines of concrete, project-specific values) plus a verified framework build, with no questionnaire.
- **9 defined agent roles** — Brief Architect, Art Director, Design Spec Writer, Design Systems Engineer, Motion
  Choreographer, Product Logic Engineer, Frontend Engineer, Accessibility & Responsive Auditor, Critic & Sign-off.
- **Real stack by default** — React + Vite + TypeScript + Tailwind CSS + `motion` (Framer Motion). Next.js for
  content/full-stack sites. Static HTML/CSS only when explicitly requested.
- **Mandatory craft and functional logic** — entrance choreography, scroll reveals, hover/press feedback, view
  transitions, spring/cubic-bezier easing, working state, forms, validation, loading/empty/error states. No dead
  buttons, no `href="#"`.
- **Variants in chat → one DESIGN.md** — 3 distinct directions in chat; only the selected one becomes a single
  editable `DESIGN.md`. No abandoned variant `.md` files.
- **Codified rules and gates** — 15 rules (R1–R15) and 9 must-pass gates (G1–G9).
- **`Test <topic>` entry point** — builds a complete, polished website example in a real framework for any topic.

## Skill files

| File | Purpose |
|------|---------|
| `SKILL.md` | Rules, quality bar, anti-slop, autopilot contract, roles, workflow |
| `references/anti-slop.md` | Hard bans and positive replacements |
| `references/next-gen-craft.md` | Composition, typography, color, material, motion, functional polish |
| `references/one-line-expansion.md` | Exact 1-line → 12-section DESIGN.md autopilot contract |
| `references/agent-roles.md` | 9 defined roles, responsibilities, blocking checks, operating flow |
| `references/gate-checklist.md` | Gates G1–G9 including G9 anti-slop & next-gen craft |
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
| `references/design-process.md` / `references/design-critique-checklist.md` | Process and critique |
| `templates/design-md-template.md` | The 12-section, 100+ line DESIGN.md structure |
| `templates/design-brief.md`, `templates/variant-picker.md`, `templates/continuation-decision.md` | Supporting templates |
| `scripts/check_design_gates.py` | Gate + anti-slop checker for DESIGN.md |

## UniDesign in Action: TesAgent

This demo website was created in a single pass using the UniDesign skill and the prompt below.

> Design a professional, minimalist website for **TesAgent**, a CLI coding AI agent. Present its features, free models, supported providers, and other key capabilities in a clear, compelling way. Use polished animations where they enhance the experience. Take visual inspiration from OpenCode and Ponytail, but create an original design.

> **Tip:** You can mention the UniDesign skill anywhere in your prompt.

**View the live website:** [tesagent-demo.vercel.app](https://tesagent-demo.vercel.app)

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

This is a markdown-based skill; there is no build step for the skill itself. Before publishing, verify:

- All `references/` and `templates/` links in `SKILL.md` resolve to existing files.
- `python scripts/check_design_gates.py DESIGN.md` reports PASS for generated specs.
- External links in `references/curated-references.md` are reachable — run
  `python scripts/validate_links.py references/curated-references.md`.
- For generated projects: `npm run build` succeeds and verified in the browser at desktop and mobile widths.

Script dependencies: `requests`, `beautifulsoup4` — install with `pip install requests beautifulsoup4`.

## License

MIT. See `LICENSE`.
