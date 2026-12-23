# Gate Checklist

Codified phase gates. The agent may not proceed past a gate until every item in that gate passes. Violations block progression.

## Gate G1 — Brief discovery (must pass before any visual work)

- [ ] Goal restated in agent's own words
- [ ] Primary audience identified (role, expertise, goals)
- [ ] Primary task identified (what the user accomplishes)
- [ ] Hard constraints listed (platform, brand, technical, deadline, regulatory)
- [ ] Soft constraints listed (tone, references, aspirational examples)
- [ ] Reference links collected (1–3 max), each labeled "inspiration" or "pattern library" with the aspect it exemplifies
- [ ] Assumptions logged with validation plan
- [ ] No visual work started before this gate passes

## Gate G2 — Task clarity (must pass before visual refinement)

- [ ] Primary task unmistakable within 5 seconds of viewing
- [ ] Secondary tasks distinguishable but not competing
- [ ] Key information visible without unnecessary scrolling
- [ ] User can answer "What do I do next?" without guesswork
- [ ] Primary call-to-action is the most visually prominent interactive element
- [ ] No decorative element competing with the primary task

## Gate G3 — Accessibility (WCAG 2.2 AA) — must pass before implementation

- [ ] Heading hierarchy correct (h1–h6, no skipped levels)
- [ ] Landmark regions present (nav, main, article, aside, footer)
- [ ] Page language declared (`<html lang="...">`)
- [ ] All functionality operable via keyboard (Tab/Shift+Tab/Enter/Space/Escape)
- [ ] Logical focus order matching visual layout
- [ ] Visible focus indicator on every focusable element (3:1 contrast minimum)
- [ ] Modals/drawers/popups focus-trapped and dismissible with Escape
- [ ] Form fields have associated `<label>` or `aria-label` (not placeholder-only)
- [ ] Buttons/links have descriptive text making sense out of context
- [ ] Contrast: 4.5:1 normal text, 3:1 large text and UI components
- [ ] Color not the only means of conveying meaning (errors, required, status)
- [ ] Touch targets minimum 44×44px
- [ ] Informative images have meaningful alt text; decorative images `alt=""`
- [ ] Clear, specific error messages indicating problem and fix
- [ ] Destructive actions confirmed with a clear dialog

## Gate G4 — Responsive behavior — must pass before implementation

- [ ] Layout reflows gracefully at all key breakpoints (mobile/tablet/desktop/wide)
- [ ] No horizontal scrolling at any breakpoint or 200% zoom
- [ ] Interactive elements reachable and usable on narrow screens
- [ ] Content priority shifts appropriately across screen sizes
- [ ] Images/media use `max-width: 100%; height: auto;`
- [ ] Fluid typography using `clamp()` where appropriate
- [ ] Navigation collapses to hamburger/vertical on narrow screens
- [ ] Tested at 360px, 768px, 1024px, 1440px+ and unusual widths

## Gate G5 — Visual coherence and craft — must pass before user presentation

- [ ] A named art direction with explicit rationale tied to product/audience
- [ ] Distinctive typography pairing, deliberate color roles, consistent spacing rhythm, and intentional composition
- [ ] Not a generic template or flat static layout; visual hierarchy is clear and memorable
- [ ] Component variation intentional and consistent within context
- [ ] Visual language matches industry, audience expectations, brand positioning
- [ ] Tone and terminology resonate with target users
- [ ] Cultural/regional considerations (text direction, date/number formats) considered
- [ ] Every visual module has a communication job tied to a user task

## Gate G6 — Interaction states, motion, and functional logic

- [ ] All interactive elements have focus, hover, active, disabled, loading states
- [ ] Every control is functional — no dead buttons, `href="#"`, or non-submitting forms
- [ ] Real state and feedback: filtering, validation, modals/drawers, toasts, loading/empty/error states
- [ ] Hover appropriate for input method (not relied upon by keyboard users)
- [ ] Entrance choreography present (staggered hero / first screen)
- [ ] Scroll-triggered reveals and intentional view/page transitions present
- [ ] Spring or custom cubic-bezier easing; no raw `linear` or abrupt state swaps
- [ ] `prefers-reduced-motion` honored (static alternative or <50ms opacity-only, all content visible)
- [ ] No flashing content in 3–55 Hz range
- [ ] Motion not required to understand or operate the interface
- [ ] Motion interruptible/dismissible by user action

## Gate G7 — Content quality and factual integrity

- [ ] All copy final or clearly marked as placeholder
- [ ] No invented facts, metrics, customer claims, or brand facts
- [ ] Placeholders labeled and dated
- [ ] Copy length appropriate for audience and context
- [ ] Assumptions explicitly labeled

## Gate G8 — Implementation feasibility

- [ ] One `DESIGN.md` contains all 12 mandatory sections with project-specific values (target 100–160 lines)
- [ ] Design specifications complete and accurate (type scale, color values, spacing, component dimensions, states, motion)
- [ ] Components align with existing design system where one exists
- [ ] New components documented with purpose, variants, states, accessibility notes
- [ ] Stack justification references at least 2 evaluation criteria
- [ ] Project structure and folder convention defined
- [ ] State management strategy chosen
- [ ] CSS architecture selected (methodology, variables, theming)
- [ ] Build succeeds (`npm run build` or equivalent) and primary interactive flow verified
- [ ] No abandoned variant `.md` files

## Gate G9 — Anti-slop & next-generation craft (hard gate)

- [ ] No neon accents, cyberpunk glow, near-black + luminous accent by reflex, or glowing shadows
- [ ] No grids everywhere: no dotted/graph-paper/blueprint backgrounds, no card-grid-everything, no repeated 3-column
      feature-card sections, no equal boxes for unequal content
- [ ] No glassmorphism by default, no floating orbs/blobs/particles, no mesh/purple-blue gradients, no gradient text
- [ ] No generic hero template (pill badge + giant gradient headline + two buttons + 3 stat cards + fake logo strip)
- [ ] No invented social proof, lorem ipsum, hype vocabulary, emoji icons, or stock-photo clichés
- [ ] No fade-up on every section, parallax on text, scroll-jacking, or uncontrolled decorative loops
- [ ] One clear focal point per screen, deliberate asymmetric composition, and 30–45% breathing room where editorial
- [ ] Subject-derived restrained accent with documented rationale; not a random default palette
- [ ] Expressive typographic pairing with fluid scale, optical tracking, and disciplined weights
- [ ] One bespoke motif derived from the actual product, used with restraint
- [ ] Four-layer motion choreography (entrance, scroll, interaction, transitions) + one signature moment
- [ ] Every control functional; real state, validation, loading/empty/error states

## Self-correction loop (max 3 cycles)

1. Run the failing gate checklist on the current variant.
2. For each failed item: explain why it failed + propose a concrete fix.
3. Revise the variant.
4. Re-run the gate.
5. If still failing after 3 cycles, flag to the user and ask how to proceed.

## How to use

Run gates in order: G1 → G2 → G3 → G4 → G5 → G6 → G7 → G8 → G9. Do not skip G3 (accessibility), G4 (responsive),
or G9 (anti-slop) for any project. For small tasks, G1–G2 may be combined.
