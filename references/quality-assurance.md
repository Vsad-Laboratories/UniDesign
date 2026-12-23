# Quality Assurance

Final quality checks and sign-off criteria for design deliverables.

## Final quality check

Before sign-off, confirm each of the following:

### Deliverable matches the request
- [ ] The final artifact is the type requested (visual concept, wireframe, design spec, implementation handoff, etc.).
- [ ] If the user requested a specific style or format, the deliverable matches that request.
- [ ] No mixed deliverable types without clear labeling (e.g., a wireframe that includes high-fidelity visual elements should be labeled as such).

### All assumptions are labeled
- [ ] Any assumption made during the design process is explicitly marked as an assumption.
- [ ] No invented customer claims, metrics, brand facts, or content without clear labeling.
- [ ] Placeholders are noted and will be replaced before launch.

### Accessibility basics are addressed
- [ ] Heading hierarchy is correct and not skipped.
- [ ] Form fields have labels (not placeholder-only).
- [ ] Focus indicator is present and visible.
- [ ] Contrast ratios meet minimum WCAG 2.2 AA requirements (4.5:1 normal text, 3:1 UI components/large text).
- [ ] Color is not the only means of conveying meaning.

### Responsive behavior is verified
- [ ] Layout reflows at key breakpoints without horizontal scrolling.
- [ ] Interactive elements are usable on narrow screens.
- [ ] 200% zoom reflow test passed (no loss of functionality or content).

### Interaction states are defined
- [ ] All interactive elements have focus, hover, active, and disabled states.
- [ ] Loading and error states are present where needed.

### Motion and functional logic (mandatory)
- [ ] Entrance choreography, scroll reveals, hover/press states, and view transitions are implemented.
- [ ] Easing is spring or custom cubic-bezier, never raw `linear`.
- [ ] All controls are functional — no dead buttons, `href="#"`, or non-submitting forms.
- [ ] Real state, validation, loading, empty, and error states are implemented.
- [ ] `prefers-reduced-motion` is honored with all content visible.
- [ ] No flashing content in the 3–55 Hz range.

### Anti-slop and next-generation craft (hard gate G9)
- [ ] No neons, glowing borders, purple-blue/mesh gradients, gradient text, or glassmorphism by reflex.
- [ ] No dotted/blueprint grids, no card-grid-everything, no repeated 3-column feature-card sections.
- [ ] No fake logos/testimonials/metrics, no lorem ipsum, no hype vocabulary, no emoji icons.
- [ ] No fade-up on every section, parallax on text, scroll-jacking, or uncontrolled decorative loops.
- [ ] One focal point per screen, deliberate asymmetric composition, subject-derived accent, one bespoke motif.

### Build and single-spec verification
- [ ] `npm run build` (or framework equivalent) succeeds with no errors.
- [ ] Primary interactive flow tested end-to-end.
- [ ] One `DESIGN.md` with all 12 sections (100+ lines) exists and matches the implementation; no abandoned variant `.md` files.
- [ ] `python scripts/check_design_gates.py DESIGN.md` reports PASS.

### Content is reviewed
- [ ] All copy is final or clearly marked as placeholder.
- [ ] No invented facts, metrics, or customer claims.
- [ ] Text is free of spelling and grammar errors (or marked as needing review).

### Specifications are complete (for design-spec deliverables)
- [ ] Type scale with sizes, line heights, and weights documented.
- [ ] Color roles and values documented.
- [ ] Spacing system documented.
- [ ] Component dimensions and states documented.
- [ ] Motion transition durations and easing documented.

### Implementation feasibility (if handoff is included)
- [ ] Design specs can be reasonably implemented with the project's tech stack.
- [ ] New components are documented with purpose, variants, and accessibility notes.
- [ ] Tokens (colors, typography, spacing) are consistent with the project's existing system.

## Sign-off

Do not sign off until all "yes" items are confirmed. Flag any items that cannot be confirmed and note them as known issues to be resolved before launch. Record the sign-off date and reviewer.

## Last checked

- Source last checked: December 2026.