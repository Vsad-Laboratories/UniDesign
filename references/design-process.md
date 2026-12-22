# Design Process

A flexible, context-sensitive design process that adapts to the project size and complexity.

## When to use

- For any new design task — website, web app, desktop app, or mobile interface.
- Scale the discovery depth: small familiar tasks need minimal steps; novel or high-consequence projects should follow all steps.

## Process steps

### 1. Define the problem
- Restate the goal in user-centered terms: "Who is this for, what are they trying to accomplish, and why does it matter?"
- Identify the primary task(s) and secondary tasks.
- Note any explicit constraints (deadline, platform, brand, regulatory).

### 2. Understand the users
- If user research is available, summarize key findings: goals, pain points, expertise level, mental models.
- If no research is available, state reasonable assumptions and note them as such.
- Avoid inventing personas or customer claims.

### 3. Identify success criteria
- If metrics are provided (conversion rate, task completion, etc.), record them.
- If not, state reasonable assumptions and flag them for later validation.
- Success criteria guide trade-offs throughout the design.

### 4. Information architecture
- List all content sections or screens. Order by user task frequency.
- Resolve ambiguity or redundancy in content before sketching layouts.
- Produce a simple IA outline or diagram if the content map is complex.

### 5. Sketch and conceptualize
- Rough sketches (paper or digital) are fine for exploring layout options.
- Do not skip to high-fidelity too early; ideas evolve faster at low fidelity.

### 6. Visual direction
- Choose a visual language that fits the industry, audience, and brand.
- Rationale must be tied to the product and users, not personal preference.
- Flag any deliberate departure from convention and explain why it improves the product.

### 7. Layout and component design
- Design layouts that reflow across breakpoints (see references/responsive-layouts.md).
- Reuse existing components from the project's design system when they meet the need.
- Document new components with clear purpose and variants.

### 8. Interaction design
- Define states for all interactive elements (focus, hover, active, disabled, loading).
- Ensure keyboard operability and visible focus.
- Refer to references/interaction-and-motion.md for motion guidance.

### 9. Accessibility review
- Run through the accessibility checklist (references/accessibility-and-inclusive-design.md).
- Fix any blockers before proceeding to high-fidelity comps.

### 10. Responsive testing
- Verify the design reflows at all key breakpoints.
- Check zoom (200%) and narrow-screen scenarios.
- Address any reflow issues before finalizing.

### 11. Design critique
- Run the design through the prioritized checklist (references/design-critique-checklist.md).
- Address highest-impact problems first.

### 12. Reference analysis (if reference links were provided in Phase 1)
- For each reference link collected during brief discovery, analyze:
  - **Visual pattern**: Layout, spacing, composition techniques used.
  - **Typography**: Font families, sizes, line heights, weights used.
  - **Color palette**: Colors for background, primary, secondary, text and their roles.
  - **Interaction patterns**: Hover states, focus states, loading feedback, toggle states.
  - **What to adapt**: Specific techniques or decisions worth borrowing.
  - **What to discard**: Aspects that don't fit the current product's audience, industry, or constraints.
- Synthesize into a "reference summary" listing 2–3 key principles/patterns to incorporate, and 2–3 anti-patterns to avoid.
- **Crucial**: Never copy code, copywritten design assets, or brand elements directly. Extract only abstract patterns and principles. Label all assumptions.
- Output: a short reference summary (2–3 bullet points of patterns to adapt, 2–3 of anti-patterns to avoid), linked from the brief's reference section.

### 13. Handoff or implementation
- Prepare specs, assets, and documentation matching the requested deliverable type.
- Confirm all assumptions are labeled and placeholders are noted.

## Notes

- The order of steps is a guide, not a rigid mandate. Skip or iterate based on project needs.
- For small tasks (e.g., a single page or component), combine steps where makes sense.
- For large or high-consequence projects, do not skip steps 9 (accessibility) and 10 (responsive testing).