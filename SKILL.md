---
name: UniDesign
description: >
  Universal design-engineering skill. Designs and builds production-grade websites and interfaces from simple to
  professional to exceptional — real framework projects with deliberate visual direction, choreographed motion,
  functional product logic, and accessible responsive layouts. Suggests 3 directions in chat, turns the selected one
  into a single editable DESIGN.md, then implements it with React + Vite + TypeScript + Tailwind + Motion by default.
  Use for new UIs, redesigns, critiques, design specs, and "Test <topic>" examples.
metadata:
  version: "4.0.0"
---

# UniDesign

A universal design-engineering skill for building interfaces that look and behave like a real product shipped by a
capable team — not a static HTML mockup.

**What changed in v4:** The previous version produced single-file static HTML, treated motion as optional, and wrote
three separate variant files that were abandoned. That is gone. This version builds real, animated, functional
applications by default, suggests directions **in chat**, and writes **one professional DESIGN.md** for the selected
direction that you can edit later.

## The quality bar (non-negotiable)

Every website or interface produced under this skill must have all of the following. A static page with no motion,
no state, and no interaction fails this skill.

1. **Real stack, not a static file.** Default to a runnable project: React + Vite + TypeScript + Tailwind CSS +
   `motion` (Framer Motion). Next.js for content/SEO/full-stack sites, Svelte/SvelteKit when requested. Plain
   HTML/CSS/JS is **never** the default — only when the user explicitly asks for it.
2. **Deliberate art direction.** A named visual direction with a point of view: typography pairing, color roles,
   spacing rhythm, composition, image treatment, and a clear hierarchy. Editorial layouts, asymmetry, layered depth,
   and distinctive type are encouraged when they fit the brief. "Safe generic template" is a failure.
3. **Choreographed motion.** Every page has an entrance sequence (hero/stagger), scroll-triggered reveals, smooth
   hover/press/focus responses, and intentional transitions (page, modal, drawer, tab, accordion). Use spring physics
   or custom cubic-bezier easing — never raw `linear` or abrupt state swaps. Motion supports the hierarchy; it is not
   random decoration. All motion collapses cleanly under `prefers-reduced-motion` without hiding content.
4. **Real functional logic.** Interactive controls actually work: state, filtering, search, sorting, forms with
   validation and feedback, modals/drawers with focus management, tabs/carousels with keyboard support, loading and
   error states, empty states, persistence where meaningful. No dead buttons, no `href="#"`, no "coming soon" filler.
5. **Real content, real polish.** Domain-appropriate copy and data, not lorem ipsum. Micro-details: focus rings,
   skeleton states, toasts, transitions between states, responsive navigation, and considered mobile behavior.
6. **Accessibility and responsiveness are gates, not suggestions.** WCAG 2.2 AA contrast, keyboard operability,
   visible focus, semantic landmarks, 44px touch targets, no horizontal scroll at 360/768/1024/1440px or 200% zoom.

## Rules (must be followed)

| # | Rule |
|---|------|
| R1 | **Brief before visuals.** Restate goal, audience, primary task, and constraints in your own words; log assumptions in one short line. |
| R2 | **Primary task unmistakable in 5 seconds.** The main action is above the fold and visually dominant. |
| R3 | **Accessibility is a gate.** WCAG 2.2 AA contrast, keyboard, focus, labels, landmarks, non-color cues. |
| R4 | **Responsive is a gate.** Clean reflow at 360/768/1024/1440px and 200% zoom, zero horizontal scroll. |
| R5 | **Craft is mandatory, not optional.** Deliberate art direction, choreographed motion, micro-interactions, and transitions are required. Do not produce flat static pages. |
| R6 | **Label assumptions plainly.** Mark inferred content, placeholder data, and invented claims in one visible line; never pass them off as facts. |
| R7 | **Extract, don't copy.** From references, extract principles and patterns — never code, assets, or brand identity. |
| R8 | **Real stack by default.** Build in React + Vite + TS + Tailwind + Motion unless the user names another stack or explicitly requests static HTML. |
| R9 | **Motion honors the user.** Purposeful, interruptible, `prefers-reduced-motion` aware, no flashing 3–55 Hz, never required to understand content. |
| R10 | **Variants in chat, one DESIGN.md.** Suggest 3 distinct directions **in chat** — never write 3 variant `.md` files or build abandoned variants. The user's selected direction becomes **one** professional, editable `DESIGN.md` for the project. |
| R11 | **User spec is the source of truth.** Honor the user's detailed instructions over skill defaults; still run every gate. |
| R12 | **Verify before declaring done.** Run the build, check interactions, check responsive widths, fix failures before reporting. |

## Question policy (plain and direct)

- Do **not** run a questionnaire. Infer sensible defaults from the brief and state your choices in one plain line.
- Ask only when a real choice blocks progress (e.g., brand name, target platform, existing codebase constraints),
  and ask in direct plain words with a recommended default: *"I'll use React + Vite + Motion unless you want
  Next.js — say the word."*
- When variants are offered, present them in chat with a one-line rationale each and a clear default pick if the user
  does not reply. Never hide a question inside prose or generate files to force a decision.

## Variant selection → DESIGN.md

1. After the brief, suggest **3 distinct visual directions in chat** — A, B, C — each with:
   - a short name, one-line rationale tied to the audience/product,
   - palette + typography character, layout/composition idea, motion character.
2. Say plainly: *"Reply A, B, or C (or describe a hybrid). If you don't reply, I'll proceed with [default] and state it."*
3. On selection (or after one turn with no reply, stating the choice explicitly), write **one** `DESIGN.md` at the
   project root containing:
   - **Direction & rationale** — the chosen concept, audience fit, mood
   - **Color system** — semantic roles with HEX/HSL values and WCAG contrast notes
   - **Typography** — display/body/mono faces, fluid type scale, weights, tracking
   - **Spacing & layout** — scale, grid, container widths, composition rules
   - **Motion system** — entrance choreography, scroll reveals, hover/press, page/view transitions, durations,
     easings, spring parameters, reduced-motion behavior
   - **Components & states** — buttons, cards, inputs, nav, modals, default/hover/focus/active/loading/error/disabled
   - **Functional behavior** — interactive flows, state model, validation rules, feedback patterns
   - **Content & assets** — copy voice, image treatment, iconography, labeled assumptions
   - **Implementation notes** — stack, file structure, animation library, accessibility notes
4. `DESIGN.md` is a normal editable Markdown file. Later changes update that single file — no scattered variant
   documents, no abandoned specs.

## Workflow (compact, adaptive)

Scale depth to the task: a single component skips IA and full specs; a full site runs the whole cycle.

1. **Brief (R1)** — Restate goal, audience, primary task, constraints; one-line assumptions. No questions unless blocking.
2. **Directions (R10)** — Suggest 3 distinct directions in chat; user picks; write the single `DESIGN.md`.
3. **Plan** — Section/screen order by task frequency, component inventory, interactive flows, motion map, content plan.
4. **Build (R8)** — Scaffold the real project and implement `DESIGN.md` faithfully:
   - Design tokens as CSS custom properties / Tailwind theme
   - Composable typed components with real state and interaction logic
   - Motion layer: entrance choreography, scroll reveals (`whileInView` / IntersectionObserver), AnimatePresence for
     view swaps, spring hover/press, reduced-motion via `useReducedMotion` + CSS media query
   - Full states: loading, empty, error, success, disabled
   - Accessibility: landmarks, labels, focus trap in dialogs, Escape handling, keyboard navigation
5. **Verify (R12)** — Run `npm run build` (or equivalent), check the running app at desktop and mobile widths, test
   primary interactions and keyboard flow, fix every failure. Report what was checked and what could not be checked.

## Stack and motion toolkit (defaults)

| Need | Default |
|------|---------|
| App framework | React 19 + Vite + TypeScript |
| Styling | Tailwind CSS + CSS custom properties from `DESIGN.md` |
| Motion | `motion` (Framer Motion): `motion.*`, `AnimatePresence`, `useScroll`, `useReducedMotion` |
| Complex choreography | GSAP + ScrollTrigger when the design calls for pinned/scroll-linked sequences |
| Icons | `lucide-react` or a consistent inline SVG set |
| Forms & validation | Real client validation, inline errors, accessible feedback, async submit simulation or wired endpoint |
| Routing | React Router (SPA) or Next.js App Router (content/full-stack) |
| Smooth scrolling | Lenis only when it improves the design and respects reduced motion |

Motion defaults to use unless `DESIGN.md` specifies otherwise:
- Entrance: staggered `opacity 0→1`, `y 24→0`, 0.5–0.7s, `cubic-bezier(0.22, 1, 0.36, 1)` or spring
  (`stiffness 260, damping 26`)
- Scroll reveal: `whileInView`, `viewport={{ once: true, amount: 0.2 }}`, slight `y` + `opacity`
- Hover/press: 150–220ms, `scale 1.02` lift or subtle translate, active press `scale 0.98`
- View swaps: `AnimatePresence mode="wait"`, 200–320ms
- Reduced motion: instant or <50ms opacity-only, no transform, all content visible

## Entry points

### `Test <topic>` — build a complete example website

"When the user says `Test <topic>`" means: build a complete, polished, production-grade website for that topic in a
real framework — **not** a single-file static HTML page.

1. Treat `<topic>` as the brief; infer audience, primary task, content, and constraints; state assumptions in one line.
2. Suggest 3 directions in chat; on selection (or after one turn, stating the default plainly), write `DESIGN.md`.
3. Scaffold React + Vite + TS + Tailwind + Motion, implement the full site with choreographed motion, transitions,
   and working interactive logic specific to the topic (booking flow, cart, dashboard filters, search, form, etc.).
4. Run the build, verify desktop + mobile layout and primary interactions, then provide the dev command and URL.

### User-provided specification

Treat the user's spec as authoritative (R11), fill gaps with stated assumptions, suggest 3 directions in chat if the
visual direction is open, write the selected direction into `DESIGN.md`, and build + verify.

### Critique / redesign of an existing UI

Skip variant generation; run gates G2–G8 plus the motion and functional-logic checklist, return a ranked list of
concrete issues with fixes, and implement the fixes when asked.

## Verification gate (before "done")

- [ ] `npm run build` (or framework equivalent) succeeds with no errors
- [ ] No dead controls, `href="#"`, or non-functional forms
- [ ] Entrance choreography, scroll reveals, hover/press states, and view transitions all present
- [ ] `prefers-reduced-motion` respected; no content hidden when motion is off
- [ ] Primary interactive flow tested end-to-end (state changes, validation, feedback)
- [ ] Keyboard navigation and visible focus on all controls
- [ ] No horizontal scroll at 360px, 768px, 1024px, 1440px
- [ ] One `DESIGN.md` exists and matches the implementation; no abandoned variant `.md` files

## References

- `references/gate-checklist.md` — Codified gates G1–G8 (updated for craft, motion, and functional logic)
- `references/agent-teaching-guide.md` — Worked examples and self-correction loop
- `references/industry-playbooks.md` — Industry-specific visual and interaction guidance
- `references/asset-generation.md` — Tokens, SVG icons, palettes, Figma-ready specs
- `references/curated-references.md` — Real design systems and implementation references
- `references/code-principles.md` — Stack selection and implementation standards
- `references/quality-assurance.md` — Final quality checks and sign-off
- `references/accessibility-and-inclusive-design.md` — WCAG 2.2 AA
- `references/interaction-and-motion.md` — Interaction states, motion choreography, reduced motion
- `references/responsive-layouts.md` — Breakpoints, grid, reflow
- `references/design-systems-and-components.md` — Component consistency
- `references/design-process.md` — Process and critique
- `references/design-critique-checklist.md` — Design critique criteria

## Templates

- `templates/design-brief.md` — Brief + assumptions log
- `templates/variant-picker.md` — In-chat variant suggestion format + selected direction record
- `templates/continuation-decision.md` — Stack confirmation and handoff

## Tools (scripts)

- `scripts/generate_tokens.py` — Generate CSS design tokens from a JSON token spec
- `scripts/check_design_gates.py` — Heuristic check of a design artifact against gates G2–G8
- `scripts/fetch_reference.py` — Fetch a reference site and extract design-relevant info as JSON
- `scripts/validate_links.py` — Validate external links in a markdown file

## Installation

```bash
npx skills add https://github.com/Vsad-Laboratories/UniDesign --skill UniDesign
```

Or manually:

```bash
git clone https://github.com/Vsad-Laboratories/UniDesign.git
mv UniDesign ~/.agents/skills/
```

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

Read `SKILL.md` first, then `references/` and `templates/` as needed.
