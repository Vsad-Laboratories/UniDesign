# Design Critique Checklist

A prioritized checklist for reviewing designs. Identify highest-impact problems first. Explain why each issue matters and propose practical improvements before addressing lower-impact visual details.

## Task clarity and information hierarchy (HIGHEST IMPACT)
- [ ] Primary task is unmistakable within 5 seconds of viewing the page.
- [ ] Secondary tasks are distinguishable but do not compete with the primary task.
- [ ] Key information (value proposition, deadline, critical data) is visible without scrolling on the initial view where appropriate.
- [ ] User can answer "What do I do next?" without guesswork.

## Fit to product and audience (HIGH IMPACT)
- [ ] Visual language matches the industry, audience expectations, and brand positioning.
- [ ] Language, tone, and terminology resonate with the target users.
- [ ] Assumptions about user expertise are documented and reasonable.
- [ ] Cultural and regional considerations are considered (e.g., text direction, date/number formats).

## Anti-slop and next-generation craft (HIGHEST IMPACT)
- [ ] No neons, cyberpunk glow, glowing borders, purple-blue gradients, gradient text, or glassmorphism by reflex.
- [ ] No grids everywhere: no dotted/blueprint backgrounds, no repeated 3-column card grids, no equal boxes for unequal content.
- [ ] No generic hero template, fake social proof, lorem ipsum, hype vocabulary, emoji icons, or stock-photo clichés.
- [ ] No fade-up on every section, parallax on text, scroll-jacking, or uncontrolled decorative loops.
- [ ] One clear focal point per screen, asymmetric composition, deliberate negative space, and a subject-derived accent.
- [ ] Expressive typographic pairing, four-layer motion choreography, and one bespoke motif from the product.

## Visual coherence and intentionality (HIGH IMPACT)
- [ ] Design decisions (typography, color, spacing) have explicit rationale tied to the product and audience.
- [ ] No "trend-chasing" elements present without a purpose that benefits the user.
- [ ] Component variation is intentional and consistent within its context.

## Responsive behavior (HIGH IMPACT)
- [ ] Layout reflows gracefully at all key breakpoints.
- [ ] No horizontal scrolling at any breakpoint or at 200% zoom.
- [ ] Interactive elements are reachable and usable on narrow screens.
- [ ] Content priority shifts appropriately across screen sizes.

## Accessibility and keyboard usability (HIGH IMPACT)
- [ ] All functionality is operable via keyboard.
- [ ] Visible focus indicator present on every focusable element (3:1 contrast minimum).
- [ ] Form fields have associated labels or aria-labels.
- [ ] Color is not the only means of conveying meaning (required/error/status).
- [ ] Contrast ratios meet WCAG 2.2 AA minimums (4.5:1 for normal text, 3:1 for UI components and large text).

## Interaction states and feedback (MEDIUM IMPACT)
- [ ] All interactive elements have defined states (focus, hover, active, disabled, loading).
- [ ] Hover state is appropriate for the input method (not relied upon for keyboard users).
- [ ] Loading and error states are clear and actionable.
- [ ] Disabled state clearly indicates why the element is not interactable.

## Motion and reduced-motion behavior (MEDIUM IMPACT)
- [ ] Motion has a purpose; no purely decorative animation without function.
- [ ] `prefers-reduced-motion` is honored (static alternative provided).
- [ ] No flashing content in the 3–55 Hz range.
- [ ] Motion is not required to understand or operate the interface.

## Content quality and factual integrity (MEDIUM IMPACT)
- [ ] All stated facts, metrics, and brand claims are verifiable or clearly labeled as assumptions.
- [ ] Placeholder text is labeled as such and will be replaced before launch.
- [ ] Copy length is appropriate for the audience and context.
- [ ] No invented customer claims or metrics.

## Implementation feasibility and consistency (LOWER IMPACT but important)
- [ ] Design specifications (spacing, color values, typography) are complete and accurate.
- [ ] Components align with the project's existing code/design system where one exists.
- [ ] New components are documented with purpose, variants, and states.
- [ ] Handoff assets and specs are provided in the requested format.

## How to use this checklist

1. Run through the entire checklist once to get a broad view of issues.
2. Flag every item marked "No" or "Unclear."
3. Starting from the top of the list, address each issue:
   - Explain why it matters.
   - Propose a practical improvement.
   - If the fix requires significant design time, note it as a follow-up item.
4. Once all high- and medium-impact items are resolved, review lower-impact items if time permits.
5. Document revisions and confirm the design meets the original brief.