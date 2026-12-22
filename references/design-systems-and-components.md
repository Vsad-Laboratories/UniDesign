# Design Systems and Components

Guidance on component consistency, adapting from existing design systems, and building new components.

## Adapting from an existing design system

- If the project already has a design system (Tokens, component library, style guide), start by documenting what already exists.
- Identify which existing components meet the current need and which require adaptation or extension.
- Do not replicate existing components identically if the product context requires variations — document the differences and rationale.
- When creating new tokens (colors, typography, spacing), check if they conflict with existing tokens. Prefer extending existing tokens over creating new ones.

## Component consistency without sameness

- Consistency should serve the user, not impose a uniform look on every page.
- Reuse patterns when they match the task. Introduce visual variation when it improves clarity, identifies different functional areas, or supports the brand.
- Each component should have a clear purpose and rationale. Document: what it is, when to use it, and how it behaves.
- Component variants should be intentional (e.g., primary/secondary button styles, card with/without image, form field with error state). Document all variants.

## Common patterns to consider

### Buttons
- Primary: highest visual prominence, used for main call to action.
- Secondary: lower prominence, used for secondary actions.
- Tertiary/minimal: text-based or icon-only, used for subtle actions.
- States: hover, active, disabled, loading.
- Size variants: small, medium, large (document if used).

### Forms
- Labels positioned above or to the left of fields (never rely on placeholder-only labeling).
- Inline error messages with specific guidance.
- Group related fields with `<fieldset>`/`<legend>` or visual grouping.
- Submit button clearly labeled and distinguishable.

### Cards
- Card should have a clear purpose: content grouping, action Prompt, or information summary.
- Consistent card margin/padding within a given context, but cards in different contexts may legitimately differ.
- Card image: use consistent aspect ratio or object-fit treatment. Avoid decorative images that add no information.

### Navigation
- Top navigation, sidebar, footer links — each has established patterns.
- Mobile navigation: collapse pattern with clear affordance (hamburger, bottom navigation, tab bar).
- Include skip links for main navigation on wide screens.

### Tables
- Horizontally scrollable on narrow screens.
- Column headers stay visible (sticky or repeated).
- Summarize complex data for narrow views; consider reducing to key columns only.

### Empty states
- Explain what the user should do next ("No items found. Add your first item using the button below.")
- Provide an illustrative graphic that conveys meaning (not decorative filler).
- Primary call to action when appropriate.

## Building new components

- Document the component with: description, variants, states, interaction behavior, accessibility requirements, and responsive behavior.
- Keep component specs concise. A component spec is not a design system document on its own; it should link to or reference the larger system.
- Name components descriptively (e.g., `Button--primary`, not just `Blue button`).

## Documentation

- Component specs should be accessible to both designers and developers.
- If the project uses a design system platform (Figma library, Storybook, CSS modules, design tokens), publish new components there and reference them from this skill.
- Document any new tokens with: name, value, usage rules, and why they were needed.

## Last checked

- Source last checked: December 2026.