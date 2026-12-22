# UniDesign

A reusable AI-agent skill for designing, critiquing, planning, and implementing high-quality websites and user interfaces across many industries.

**When to activate this skill:** When an AI agent needs to design a new UI, critique an existing design, plan a website structure, or produce design artifacts (briefs, specs, reviews, assets) for any industry or product type.

**Core philosophy:** Understand the product, users, content, and constraints before choosing a visual direction. Adapt patterns to the industry and audience — never impose one style on every project. Avoid generic "AI-looking" defaults unless each serves a clear user purpose. Distinguish between visual concept, wireframe, design spec, and implementation deliverables. Clearly label assumptions and placeholders.

## What this skill provides

- **Codified rules with phase gates** — ten rules (R1–R10) and eight must-pass gates (G1–G8). The agent may not proceed past a gate until the gate checklist passes (accessibility, responsiveness, task clarity, visual coherence, interaction, content, feasibility).
- **Agent teaching guide** — worked examples, few-shot patterns, and explicit "how to work" instructions so the agent learns the skill before applying it.
- **One-line fast path** — a single task line expands into a full visual direction, token set, layout, and assets.
- **Variant generation + picker** — exactly three visually distinct variants; the user picks one to refine. No auto-selection.
- **Asset generation** — design tokens (CSS variables), inline SVG icon set, color palette, font pairings, Figma-ready specs, and a minimal working HTML example.
- **Adaptive agent flow** — a state machine that skips non-material phases for small tasks and runs the full cycle for large/high-consequence projects.
- **Self-correction loop** — critique → revise → re-critique until the gate passes, capped at three cycles.
- **Industry playbooks** — guidance for fintech, e-commerce, SaaS, healthcare, media, and nonprofit.
- **Curated reference library** — real, accessible links to design systems, component primitives, and accessibility resources, with request-to-reference mappings.
- **Implementation handoff** — stack selection, code principles, and a minimal working example (plain HTML/CSS/JS by default).

## Skill files

| File | Purpose |
|------|---------|
| `SKILL.md` | Rules, agent teaching guide, adaptive workflow, phase decisions, installation, usage |
| `references/gate-checklist.md` | Codified phase gates G1–G8 + self-correction loop |
| `references/agent-teaching-guide.md` | Worked examples, few-shot patterns, self-correction loop, decision points |
| `references/industry-playbooks.md` | Industry-specific guidance (fintech, e-commerce, SaaS, healthcare, media, nonprofit) |
| `references/asset-generation.md` | Token, SVG icon, color palette, font pairing, Figma-spec, working-example generation |
| `references/curated-references.md` | Curated design-system, accessibility, and implementation references with request mappings |
| `references/code-principles.md` | Code writing principles, stack selection, implementation handoff |
| `references/quality-assurance.md` | Final quality checks and sign-off criteria |
| `references/accessibility-and-inclusive-design.md` | WCAG 2.2 AA guidance |
| `references/interaction-and-motion.md` | Interaction states, motion policy, reduced-motion |
| `references/responsive-layouts.md` | Breakpoints, grid, reflow |
| `references/design-systems-and-components.md` | Component consistency and new components |
| `templates/design-brief.md` | Brief + assumptions log |
| `templates/variant-picker.md` | Three-variant presentation + user pick record |
| `templates/continuation-decision.md` | Implementation go/no-go + stack confirmation |
| `index.html` | Project website (GitHub Pages ready) |

## What the skill can and cannot do

**Can:** Produce design briefs, visual variants with rationale, gate-checked specs, design tokens, SVG icons, color palettes, font pairings, Figma-ready specs, minimal working code examples, and implementation handoffs. Teach the agent how to operate via worked examples and few-shot patterns.

**Cannot:** Browse live websites (unless given URLs), access private design files (Figma, etc.), run a build or deploy unless the environment provides the tooling, or guarantee WCAG conformance without actual testing. All external links are provided as guidance — the agent must confirm they are reachable before citing them.

## Workflow (adaptive state machine)

1. **Brief & constraint discovery** (Gate G1) — no visual work until the brief passes.
2. **Audience, task, success criteria.**
3. **Information architecture & content hierarchy.**
4. **Visual direction & variant generation** — exactly three variants.
5. **Layout, typography, color, imagery, components** — full spec per variant.
6. **Responsive, interaction, motion, accessibility gates** (G2–G8) — max three correction cycles.
7. **Variant picker & user decision** — user picks A/B/C/hybrid.
8. **Implementation decision** — code / assets only / stop.
9. **Asset generation & implementation handoff** — tokens, icons, palette, specs, example.
10. **Local dev & deployment** — `npm run dev` / deploy / skip.

## Usage

```
Use this skill to design a new UI for [industry/product type]
```

Or one-line fast path:

```
Use this skill to design [one-line task], generating 3 variants and assets
```

Read `SKILL.md`, then the agent teaching guide (`references/agent-teaching-guide.md`), then references/templates as needed.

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

## Website

A project website is included at `index.html` (GitHub Pages ready) and links to the repository.

## Validation & checks

This is a markdown-based skill; there is no build step, test suite, or linter to run. Before publishing, verify:

- All `references/` and `templates/` links in `SKILL.md` resolve to existing files.
- External links in `references/curated-references.md` are reachable.
- No placeholder claims, invented metrics, or fabricated links remain.

## License

MIT. See `LICENSE`.
