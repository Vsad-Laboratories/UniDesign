# UniDesign

A reusable AI-agent skill for designing, critiquing, planning, and implementing high-quality websites and user interfaces across many industries.

**When to activate this skill:** When an AI agent needs to design a new UI, critique an existing design, plan a website structure, or produce design artifacts (briefs, specs, reviews, assets) for any industry or product type.

**Core philosophy:** Understand the product, users, content, and constraints before choosing a visual direction. Adapt patterns to the industry and audience — never impose one style on every project. Avoid generic "AI-looking" defaults unless each serves a clear user purpose. Distinguish between visual concept, wireframe, design spec, and implementation deliverables. Clearly label assumptions and placeholders.

## What this skill provides

- **Codified rules with phase gates** — eleven rules (R1–R11) and eight must-pass gates (G1–G8). The agent may not proceed past a gate until the gate checklist passes (accessibility, responsiveness, task clarity, visual coherence, interaction, content, feasibility).
- **Agent teaching guide** — worked examples, few-shot patterns, and explicit "how to work" instructions so the agent learns the skill before applying it.
- **One-line fast path** — a single task line expands into a full visual direction, token set, layout, and assets.
- **Variant generation + picker** — exactly three visually distinct variants; the user picks one to refine. No auto-selection.
- **Asset generation** — design tokens (CSS variables), inline SVG icon set, color palette, font pairings, Figma-ready specs, and a minimal working HTML example.
- **Adaptive agent flow** — a state machine that skips non-material phases for small tasks and runs the full cycle for large/high-consequence projects.
- **Self-correction loop** — critique → revise → re-critique until the gate passes, capped at three cycles.
- **Industry playbooks** — guidance for fintech, e-commerce, SaaS, healthcare, media, and nonprofit.
- **Curated reference library** — real, accessible links to design systems, component primitives, and accessibility resources, with request-to-reference mappings.
- **Implementation handoff** — stack selection, code principles, and a minimal working example (plain HTML/CSS/JS by default).
- **Test <topic> entry point** — say "Test <topic>" with any topic to build a complete, perfect single-file website example for that topic.
- **User-provided specification entry point** — give the agent your own detailed instructions, spec, or existing work; the agent designs it professionally under this skill, treating your input as the authoritative brief while still running every gate check.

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
| `scripts/fetch_reference.py` | Fetch a reference site and extract design info as JSON |
| `scripts/validate_links.py` | Validate external links in markdown are reachable |
| `scripts/generate_tokens.py` | Generate CSS design tokens from a JSON spec |
| `scripts/check_design_gates.py` | Heuristic check of a design artifact against gates G2–G8 |

## What the skill can and cannot do

**Can:** Produce design briefs, visual variants with rationale, gate-checked specs, design tokens, SVG icons, color palettes, font pairings, Figma-ready specs, minimal working code examples, and implementation handoffs. Teach the agent how to operate via worked examples and few-shot patterns. When a user says "Test <topic>" with any topic, build a complete, perfect single-file website example for that topic. Accept your own detailed specification, instructions, or existing work and design it professionally under the skill's rules and gates.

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

## How to use — user guidance

UniDesign works in three modes. Pick the one that fits your situation:

### 1. One-line fast path (quick start)
Give a single task line and let the agent expand it into variants, assets, and a runnable example.

```
Use this skill to design a new UI for [industry/product type]
```

Use this when you want the agent to discover the audience and constraints for you.

### 2. Test <topic> (instant example)
Build a complete, perfect single-file website example for any topic with no setup.

```
Test [topic]
```

Examples: "Test a local bakery ordering page", "Test a fintech expense dashboard", "Test a nonprofit donation page".

Use this when you want a ready-to-open HTML example to evaluate the skill's output.

### 3. Your own specification (recommended for real projects)
Give the agent your detailed instructions, spec, requirements doc, or existing work. The agent treats your input as the authoritative brief, runs every gate check (accessibility, responsiveness, task clarity, visual coherence), and produces variants, assets, and implementation handoff.

```
Use this skill to design [your detailed instructions/spec/work]
```

Example: "Use this skill to design a dashboard for a clinic appointment system. Patients can book, reschedule, and cancel appointments. Doctors can view their daily schedule. Must be WCAG 2.2 AA compliant and mobile-first."

### Tips so you don't get astray
- **Be specific about constraints:** platform (web/mobile), deadline, brand guidelines, regulatory needs (HIPAA, GDPR), and technical constraints help the agent design correctly.
- **The agent will ask before coding:** after producing variants, it will show you a picker (A/B/C/hybrid) and ask whether to generate code, export assets only, or stop. It never auto-selects or auto-codes.
- **Every assumption is labeled:** if the user leaves something out, the agent marks it as an assumption with a date and a validation plan — nothing is presented as fact.
- **Gates cannot be skipped:** accessibility (WCAG 2.2 AA), responsive behavior, and task clarity are checked on every design, even when you provide a detailed spec.
- **You pick the variant:** the agent always produces three distinct options and waits for your choice (or an explicit hybrid request).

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

This is a markdown-based skill; there is no build step, test suite, or linter to run. Before publishing, verify:

- All `references/` and `templates/` links in `SKILL.md` resolve to existing files.
- External links in `references/curated-references.md` are reachable — run `python scripts/validate_links.py references/curated-references.md`.
- No placeholder claims, invented metrics, or fabricated links remain.

Script dependencies: `requests`, `beautifulsoup4` — install with `pip install requests beautifulsoup4`.

## License

MIT. See `LICENSE`.
