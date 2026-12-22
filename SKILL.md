---
name: UniDesign
description: >
  A reusable AI-agent skill for designing, critiquing, planning, and implementing high-quality websites and user interfaces
  across many industries. Adapts to product, audience, and constraints — not a one-size-fits-all visual style. Includes
  codified phase gates, an agent teaching guide, one-line-to-design fast path, asset generation, and variant picking.
---

# UniDesign

A reusable AI-agent skill for designing, critiquing, planning, and implementing high-quality websites and user interfaces
across many industries.

**When to activate this skill:** When an AI agent needs to design a new UI, critique an existing design, plan a website
structure, or produce design artifacts (briefs, specs, reviews, assets) for any industry or product type.

**What this skill provides (10x):**
- Codified **rules** with phase gates — the agent may not proceed past a gate until the gate checklist passes.
- An **agent teaching guide** — worked examples, few-shot patterns, and explicit "how to work" instructions so the agent
  learns the skill before applying it.
- A **one-line fast path** — a single task line expands into a full visual direction, token set, layout, and assets.
- **Variant generation + picker** — the agent produces 3 distinct design variants; the user picks one to refine.
- **Asset generation** — design tokens (CSS variables), inline SVG icon set, color palette, font pairings, and
  Figma-ready specs exported from the design artifact.
- **Adaptive agent flow** — a state machine that skips non-material phases for small tasks and runs the full cycle for
  large/high-consequence projects.
- **Self-correction loop** — critique → revise → re-critique until the gate passes, capped at 3 cycles.
- **User flow** — variant picker, prototype preview instructions, decision points with options (not just yes/no),
  local dev server, and integrated deployment.
- **Test <topic> entry point** — when a user says "Test <topic>" with any topic, the agent builds a complete,
  perfect website example for that topic: brief → 3 variants → gate checks → asset generation → implementation
  handoff → a single-file, runnable HTML example.
- **User-provided specification entry point** — when the user mentions the skill and gives their own detailed
  instructions, spec, or existing work, the agent designs it professionally under this skill, treating the user's
  input as the authoritative brief while still running every gate check.


**Core philosophy:** Understand the product, users, content, and constraints before choosing a visual direction. Adapt
patterns to the industry and audience — never impose one style on every project. Avoid generic "AI-looking" defaults
(gradients, glass effects, oversized heroes, excessive cards, trendy typography, animations) unless each serves a clear
user purpose. Distinguish between visual concept, wireframe, design spec, and implementation deliverables. Clearly label
assumptions and placeholders. Extract patterns and principles from references, not pixel-perfect copies.

## Rules (must be followed)

These rules are codified. The agent checks each before moving to the next phase. Violations block progression.

| # | Rule |
|---|------|
| R1 | **Brief first.** No visual work until the brief (goal, audience, primary task, constraints) is restated and assumptions are logged. |
| R2 | **Task clarity before polish.** The primary task must be unmistakable within 5 seconds before any visual refinement. |
| R3 | **Accessibility is a gate.** WCAG 2.2 AA contrast, keyboard operability, visible focus, and non-color cues must pass before proceeding to implementation. |
| R4 | **Responsive is a gate.** Layout reflows without horizontal scrolling at all breakpoints and 200% zoom before proceeding. |
| R5 | **No AI-looking defaults.** Gradients, glass effects, oversized heroes, excessive cards, trendy typography, or animation only appear with explicit rationale tied to the product/audience. |
| R6 | **Label assumptions.** Every assumption, placeholder, and invented claim is explicitly marked and dated. |
| R7 | **Extract, don't copy.** From reference links, extract abstract patterns and principles — never copy code, assets, or brand identity. |
| R8 | **Gate before implementation.** The user must explicitly approve continuation and stack before any code is generated. |
| R9 | **Motion is optional and purposeful.** Motion must have a purpose, honor `prefers-reduced-motion`, and never be required to understand the interface. |
| R10 | **One variant is not enough.** Produce exactly 3 distinct visual variants for new designs; the user picks one to refine. |
| R11 | **User specification is the source of truth.** When the user provides their own detailed spec, instructions, or work, treat it as the authoritative brief. Do not override user intent with skill defaults; still run every gate check (G2–G8) on the resulting design.

## Agent teaching guide (how to work)

Read this section *before* applying the skill. It teaches the agent how to operate UniDesign.

### The agent's job
You are a design engineer, not a template filler. For each task:
1. **Discover** the product, audience, and constraints (R1).
2. **Conceptualize** at low fidelity — sketches and outlines before high-fidelity (R2).
3. **Generate variants** — exactly 3 visually distinct options (R10).
4. **Critique** each variant against the gate checklist (R2–R9).
5. **Self-correct** — revise the weakest variant until its gate passes (max 3 cycles).
6. **Present** variants to the user with a picker and rationale.
7. **After the user picks**, produce the design artifact, assets, and implementation handoff for the chosen variant.

### Worked example (one-line fast path)

**User input:** *"Design a landing page for a local bakery that takes online cake orders."*

**Step 1 — Brief (R1):**
- Goal: Let local customers browse cake catalog and place orders online.
- Audience: Local residents, non-technical, mobile-first, ordering for events/daily treats.
- Primary task: View cakes → select cake → place order.
- Constraints: Web (mobile-first), local delivery area, no existing brand, launch in 2 weeks.

**Step 2 — Task clarity (R2):**
- Primary CTA "Order a Cake" visible above the fold.
- Cake catalog with prices and "Add to Order" buttons.
- No hero video or decorative animation that competes with ordering.

**Step 3 — Generate 3 variants (R10):**
- Variant A: Warm, rustic — terracotta + cream, serif headings, handcrafted photography, grid of cake cards.
- Variant B: Modern clean — white + charcoal, sans-serif, flat illustrations, minimal cards, high whitespace.
- Variant C: Playful bold — magenta + yellow, rounded components, icon-heavy, large product photography.

**Step 4 — Critique each against gates (R2–R9):** Check contrast, keyboard, responsive, no AI defaults, assumptions labeled.

**Step 5 — Present:** Show the 3 variants with pros/cons and a one-line picker for the user.

### Few-shot patterns
- **Small task** (single component): Skip IA sketch, combine steps 1–4, produce 3 mini-variants, one gate pass.
- **Large task** (multi-page app): Run all phases, full IA, full gate suite, 3 variants, max 3 correction cycles.
- **Critique task** (existing design): Skip variant generation; run gate checklist on the existing design, produce review + fixes.

### Self-correction loop
After producing a variant, run it through the gate checklist (references/gate-checklist.md). For every failed item:
1. Explain why it failed.
2. Propose a concrete fix.
3. Revise the variant.
4. Re-run the gate.
Cap at 3 revision cycles. If still failing after 3 cycles, flag to the user and ask how to proceed.

## Workflow (adaptive state machine)

The workflow is a state machine. Phase depth scales with task size:

- **Small/familiar task** (single page or component): Phases 1–4 combined → 3 mini-variants → gate → pick → spec/assets → done.
- **Standard task** (multi-section page): All 6 phases → 3 variants → gate → pick → spec/assets → implementation option.
- **Large/high-consequence task** (multi-page app, regulated industry): All 6 phases + industry playbook + full gate suite → 3 variants → max 3 correction cycles → pick → spec/assets → implementation.

### Phase 1 — Brief and constraint discovery
- Restate goal, primary audience, primary task in your own words.
- Hard constraints: platform, brand guidelines, technical constraints, deadline, regulatory.
- Soft constraints: tone, competitor references, aspirational examples.
- Reference links: collect 1–3 URLs max; label each as "inspiration" or "pattern library" with the aspect it exemplifies.
- Output: brief summary + reference links + assumptions log.

### Phase 2 — Audience, task, success criteria
- Target users, expertise level, primary/secondary tasks.
- Success metrics or stated assumptions.
- Output: audience/task/success-criteria statement.

### Phase 3 — Information architecture and content hierarchy
- Content sections ordered by task frequency.
- Simple IA outline/diagram if complex.
- Output: content hierarchy + IA sketch.

### Phase 4 — Visual direction and rationale (variant generation)
- Choose visual language from industry/audience/brand. Do not default to AI-looking styles without reason.
- Generate exactly 3 visually distinct variants.
- For each variant: visual direction note + rationale + token proposal (color roles, type scale, spacing).
- Output: 3 variants with rationale.

### Phase 5 — Layout, typography, color, imagery, components
- Per variant: layout sketch, type scale, color roles (4.5:1 normal / 3:1 large text WCAG 2.2 AA), component list, imagery/icons (labeled placeholders).
- Output: full design spec per variant.

### Phase 6 — Responsive, interaction, motion, accessibility gates
- Responsive breakpoints + reflow test (no horizontal scroll, 200% zoom).
- Interaction states: focus, hover, active, disabled, loading.
- Motion policy: purpose + `prefers-reduced-motion` + no flashing 3–55 Hz.
- Accessibility audit: semantic HTML, keyboard, labels, contrast, alt text.
- Output: gate-passed variant spec (max 3 correction cycles).

### Phase 7 — Variant picker and user decision
Present to the user:
```
I've generated 3 design variants for [project]. Pick one to refine:

[A] Variant A — [name]: [one-line rationale]
[B] Variant B — [name]: [one-line rationale]
[C] Variant C — [name]: [one-line rationale]

Respond with A, B, or C. You may also request a hybrid (e.g., "A's layout with C's colors").
```
Do not auto-select. Wait for the user's pick.

### Phase 8 — Implementation decision
Before code, ask:
```
The [chosen variant] design is ready. How would you like to proceed?

[A] Generate implementation code (I'll select the stack)
[B] Generate implementation code with a specific stack: __________
[C] Export design assets + specs only (no code)
[D] Stop here; keep the design artifact

Respond with A, B, C, or D.
```
If A or B, run the technology evaluation checklist (references/code-principles.md) and document stack justification. If C, export tokens/SVG/specs. If D, stop.

### Phase 9 — Asset generation and implementation handoff
- Design tokens as CSS variables (`--color-primary`, `--type-scale-h1`, `--spacing-4`, etc.).
- Inline SVG icon set (meaningful, consistent, labeled).
- Color palette + font pairings.
- Figma-ready specs: dimensions, spacing, component states, motion durations/easing.
- Minimal working example (plain HTML/CSS/JS by default; optional React/Vite variant).
- Output: asset bundle + implementation start kit.

### Phase 10 — Local development and deployment
Ask:
```
The UI is developed. How would you like to proceed?

[A] Run the development server locally: `npm run dev` (or stack equivalent)
[B] Deploy to a hosting platform (I'll scan for Vercel/Cloudflare Pages/Netlify MCPs)
[C] Skip; code is ready in the codebase
```
If A, provide exact command and local URL. If B, scan configs and deploy. If C, document and stop.

## Test <topic> entry point — build a perfect website example

When the user says "Test <topic>" with any topic (e.g., "Test a local bakery ordering page", "Test a fintech expense dashboard", "Test a nonprofit donation page"), the agent builds a complete, perfect website example for that topic:

1. **Treat <topic> as the design task.** Run Phase 1 (brief discovery) treating the topic as the goal, inferring audience, primary task, and constraints from the topic name; label inferences as assumptions.
2. **Generate exactly 3 variants** (rule R10) suited to the topic's industry (use references/industry-playbooks.md).
3. **Run gate checks** G2–G8 (task clarity, accessibility WCAG 2.2 AA, responsive, visual coherence, interaction/motion, content, feasibility) with max 3 self-correction cycles.
4. **Present the variant picker** (Phase 7). If the user does not pick within one turn, select the variant that best fits the topic and state the choice explicitly.
5. **Generate assets** (Phase 9): design tokens (CSS variables), inline SVG icons, color palette, font pairings, Figma-ready specs.
6. **Produce a single-file, runnable HTML example** that implements the chosen variant using only the generated tokens — zero build step, openable directly in a browser.
7. **Offer implementation decision** (Phase 8) and local dev/deploy (Phase 10) as optional follow-ups.

Output: the single-file HTML example plus the asset bundle (tokens, icons, palette, specs). The example must open and render correctly with no external dependencies.

## User-provided specification entry point — design from your own instructions

When the user mentions the skill and provides their own detailed specification, prompt, instructions, or existing work (e.g., a feature description, a rough spec, a requirements doc, or an existing design to refine), the agent designs it professionally under this skill:

1. **Treat the user's input as the authoritative brief.** Restate the user's goal, audience, primary task, and constraints in your own words (Phase 1). Label anything the user did not specify as an assumption (R6).
2. **Honor the user's intent first.** Do not override the user's stated preferences, required features, or constraints with skill defaults. Where the user is underspecified, propose sensible defaults and flag them as assumptions for the user to confirm.
3. **Run the full adaptive workflow** (Phases 1–10): audience/task → information architecture → 3 visual variants → gate checks → variant picker → user decision → asset generation → implementation handoff → local dev/deploy.
4. **Generate exactly 3 variants** (rule R10) unless the user explicitly asks for a single design. Present the variant picker (Phase 7).
5. **Run all gate checks** G2–G8 regardless of how detailed the user's spec was — a detailed spec does not waive accessibility, responsive, or clarity requirements.
6. **Preserve consistency across revisions.** If the user requests changes, revise the chosen variant while keeping the design system (tokens, components, spacing) consistent; document what changed and why.

Output: design brief restated from the user's spec, 3 variants with rationale, gate-passed chosen variant, asset bundle (tokens, icons, palette, specs), and a runnable HTML example or implementation handoff per the user's decision.

## Using the reference files

- `references/gate-checklist.md` — Codified phase gates with must-pass checklists (R2–R9).
- `references/agent-teaching-guide.md` — Expanded worked examples, few-shot patterns, self-correction loop details.
- `references/industry-playbooks.md` — Industry-specific guidance (fintech, e-commerce, SaaS, healthcare, media, nonprofit).
- `references/asset-generation.md` — Token, SVG icon, color palette, and Figma-spec generation procedures.
- `references/curated-references.md` — Curated library of real design systems, accessibility, and implementation references with request-to-reference mappings.
- `references/code-principles.md` — Code writing principles, stack selection, implementation handoff.
- `references/quality-assurance.md` — Final quality checks and sign-off criteria.
- `references/accessibility-and-inclusive-design.md` — WCAG 2.2 AA guidance.
- `references/interaction-and-motion.md` — Interaction states, motion policy, reduced-motion.
- `references/responsive-layouts.md` — Breakpoints, grid, reflow.
- `references/design-systems-and-components.md` — Component consistency and new components.

## Templates

- `templates/design-brief.md` — Brief + assumptions log.
- `templates/variant-picker.md` — 3-variant presentation + user pick record.
- `templates/continuation-decision.md` — Implementation go/no-go + stack confirmation.

## Tools (scripts)

Executable Python utilities the agent can run for actions it cannot do natively:

- `scripts/fetch_reference.py` — Fetch a reference website and extract design-relevant info (title, headings, color mentions, internal/external links) as JSON for citation as inspiration.
- `scripts/validate_links.py` — Validate that all external links in a markdown file are reachable (run before publishing or citing a reference).
- `scripts/generate_tokens.py` — Generate CSS design-token custom properties from a JSON token spec.
- `scripts/check_design_gates.py` — Quick heuristic check of a design artifact against gates G2–G8.

Scripts live in `scripts/`. Run with `python scripts/<name>.py ...`. Dependencies: `requests`, `beautifulsoup4` (install via `pip install requests beautifulsoup4`).

## Installation

### Via `npx skills add` (recommended)
```bash
npx skills add https://github.com/Vsad-Laboratories/UniDesign --skill UniDesign
```
Files available at `~/.agents/skills/UniDesign/`.

### Manual installation
```bash
git clone https://github.com/Vsad-Laboratories/UniDesign.git
mv UniDesign ~/.agents/skills/
```

## Usage

```
Use this skill to design a new UI for [industry/product type]
```

Or one-line fast path:
```
Use this skill to design [one-line task], generating 3 variants and assets
```

Or the Test entry point:
```
Test [topic]
```
(e.g., "Test a local bakery ordering page", "Test a fintech expense dashboard")

Or provide your own specification:
```
Use this skill to design [your detailed instructions/spec/work]
```
(e.g., "Use this skill to design a dashboard for a clinic appointment system. Patients can book, reschedule, and cancel appointments. Doctors can view their daily schedule. Must be WCAG 2.2 AA compliant and mobile-first.")

Read `SKILL.md`, then the agent teaching guide, then references/templates as needed.
