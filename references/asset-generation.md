# Asset Generation

Procedures for generating design assets from a design artifact. All assets are offline and reproducible (CSS/SVG-native; no external image-generation APIs unless the user supplies keys).

## A1 — Design tokens (CSS variables)

Generate a token file (`design-tokens.css`) from the approved variant's spec:

```css
:root {
  /* Color roles */
  --color-background: #ffffff;
  --color-surface: #f8fafc;
  --color-primary: #0f172a;
  --color-primary-hover: #1e293b;
  --color-secondary: #64748b;
  --color-accent: #0ea5e9;
  --color-error: #ef4444;
  --color-success: #22c55e;
  --color-warning: #f59e0b;
  --color-text-primary: #0f172a;
  --color-text-secondary: #475569;
  --color-text-muted: #94a3b8;
  --color-border: #e2e8f0;
  --color-focus-ring: #0ea5e9;

  /* Typography */
  --type-scale-h1: clamp(2rem, 4vw, 3rem);
  --type-scale-h2: clamp(1.5rem, 3vw, 2.25rem);
  --type-scale-h3: clamp(1.25rem, 2.5vw, 1.5rem);
  --type-scale-body: clamp(1rem, 1.2vw, 1.125rem);
  --type-scale-small: 0.875rem;
  --line-height-tight: 1.25;
  --line-height-normal: 1.5;
  --line-height-relaxed: 1.75;
  --font-family-sans: system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
  --font-family-serif: Georgia, "Times New Roman", serif;
  --font-family-mono: ui-monospace, SFMono-Regular, Menlo, monospace;
  --font-weight-normal: 400;
  --font-weight-medium: 500;
  --font-weight-semibold: 600;
  --font-weight-bold: 700;

  /* Spacing (8px grid) */
  --spacing-1: 0.25rem;
  --spacing-2: 0.5rem;
  --spacing-3: 0.75rem;
  --spacing-4: 1rem;
  --spacing-5: 1.25rem;
  --spacing-6: 1.5rem;
  --spacing-8: 2rem;
  --spacing-10: 2.5rem;
  --spacing-12: 3rem;
  --spacing-16: 4rem;

  /* Border radius */
  --radius-sm: 0.25rem;
  --radius-md: 0.375rem;
  --radius-lg: 0.5rem;
  --radius-full: 9999px;

  /* Motion */
  --motion-fast: 150ms ease-out;
  --motion-normal: 200ms ease-out;
  --motion-slow: 300ms ease-out;
  --motion-reduced: 0ms;
}
```

**Procedure:**
1. Extract color roles, type scale, spacing, radius, motion from the variant spec.
2. Map each to a CSS custom property following the naming convention above.
3. Document each token: name, value, usage rules, why it was needed (link to references/design-systems-and-components.md).
4. Export `design-tokens.css` plus a `tokens.md` spec table.

## A2 — Color palette

Generate a semantic color palette from the variant's color roles:

| Role | Variable | Value | Usage |
|------|----------|-------|-------|
| Background | `--color-background` | #ffffff | Page background |
| Surface | `--color-surface` | #f8fafc | Card/surface backgrounds |
| Primary | `--color-primary` | #0f172a | Main actions, brand |
| Primary hover | `--color-primary-hover` | #1e293b | Primary button hover |
| Secondary | `--color-secondary` | #64748b | Secondary actions |
| Accent | `--color-accent` | #0ea5e9 | Highlights, links |
| Error | `--color-error` | #ef4444 | Error states |
| Success | `--color-success` | #22c55e | Success states |
| Warning | `--color-warning` | #f59e0b | Warning states |
| Text primary | `--color-text-primary` | #0f172a | Headings, body |
| Text secondary | `--color-text-secondary` | #475569 | Secondary text |
| Text muted | `--color-text-muted` | #94a3b8 | Disabled, captions |
| Border | `--color-border` | #e2e8f0 | Dividers, input borders |
| Focus ring | `--color-focus-ring` | #0ea5e9 | Focus indicator |

**Validation:** Check every text/background pairing meets 4.5:1 (normal) / 3:1 (large/UI). Flag failures before export.

## A3 — SVG icon set

Generate inline SVG icons from the component list. Rules:
- One icon per component action (menu, search, cart, close, chevron, etc.).
- 24×24 viewBox, `currentColor` fill, `stroke` optional.
- Meaningful and consistent style (all outline or all filled — do not mix).
- Labeled with `<title>` for accessibility; decorative icons use `aria-hidden="true"`.
- Export as `icons.svg` sprite plus individual component inline examples.

Example icon:
```svg
<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-label="Search">
  <circle cx="11" cy="11" r="8"/>
  <path d="m21 21-4.3-4.3"/>
</svg>
```

## A4 — Font pairings

Select font pairings based on industry/audience (from references/industry-playbooks.md):

| Industry | Headings | Body | Reason |
|----------|----------|------|--------|
| Fintech | Inter / system-ui | Inter / system-ui | Legibility, numeric clarity |
| E-commerce | system-ui | system-ui | Product focus, speed |
| SaaS | Inter / system-ui | Inter / system-ui | Clean, scannable |
| Healthcare | system-ui | system-ui | Calm, legible, large touch targets |
| Media | Georgia / serif | system-ui | Readability, editorial |
| Nonprofit | system-ui | system-ui | Mission clarity, accessibility |

**Procedure:** Choose headings + body from system fonts by default (zero load, accessible). If a custom font is justified, document the licensing and fallback stack.

## A5 — Figma-ready specs

Export a spec table for the chosen variant:

| Component | Width | Height | Padding | Margin | Border radius | Background | Border | States |
|-----------|-------|--------|---------|--------|---------------|------------|--------|--------|
| Button primary | auto | 44px | 12px 24px | — | 8px | var(--color-primary) | none | default/hover/active/disabled/loading |
| Button secondary | auto | 44px | 12px 24px | — | 8px | transparent | 1px var(--color-border) | default/hover/active/disabled |
| Input | 100% | 44px | 12px 16px | — | 8px | var(--color-background) | 1px var(--color-border) | default/focus/error/disabled |
| Card | 100% | auto | 24px | var(--spacing-4) | 12px | var(--color-surface) | 1px var(--color-border) | — |

Include motion specs:
| Transition | Property | Duration | Easing | Reduced-motion |
|------------|----------|----------|--------|----------------|
| Button hover | background-color, transform | 200ms | ease-out | 0ms |
| Modal entrance | opacity, transform | 300ms | ease-out | 0ms |
| Card hover | transform, box-shadow | 200ms | ease-out | 0ms |

## A6 — Minimal working example

Generate a single-file HTML/CSS/JS example (zero build step) implementing the primary component(s) of the chosen variant:

```html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<link rel="stylesheet" href="design-tokens.css">
<style>/* component CSS using tokens */</style>
</head>
<body>
<!-- semantic HTML component -->
<script>/* minimal interactivity */</script>
</body>
</html>
```

**Procedure:**
1. Use only the generated tokens (no hardcoded values).
2. Implement all interaction states (focus, hover, active, disabled, loading).
3. Honor `prefers-reduced-motion`.
4. Responsive at 360px–1440px+.
5. Keyboard operable, visible focus.
6. Provide optional React/Vite variant if the user selected that stack (Phase 8).

## Output

Export to a folder named `assets/`:
- `design-tokens.css`
- `tokens.md`
- `color-palette.md`
- `icons.svg` + component icon examples
- `font-pairings.md`
- `figma-specs.md`
- `index.html` (minimal working example)
- `README.md` (how to use the assets)
