# Accessibility and Inclusive Design

Core guidance for making designs accessible and usable for diverse audiences. Refer to WCAG 2.2 AA as a design target — do not claim conformance without testing.

## Semantic structure

- Use a correct heading hierarchy (h1–h6). Do not skip levels (h1 → h3 → h2 is incorrect).
- Use landmark regions (`<nav>`, `<main>`, `<article>`, `<aside>`, `<footer>`) so users of assistive technology can navigate the page.
- Ensure the page language is declared (`<html lang="...">`).
- Order content in a logical reading sequence; visual order should match DOM order.

## Keyboard operation

- All functionality must be operable via keyboard alone (Tab/Shift+Tab, Enter, Space, Escape).
- Focus order should be logical and match the visual layout.
- Modals, drawers, and popups must be focus-trapped and dismissible with Escape.
- Do not trap focus permanently; users must be able to exit.

## Visible focus

- Visible focus indicator on every focusable element.
- Focus contrast ratio: at least 3:1 against the surrounding UI and 3:1 against adjacent colors.
- Do not remove or customize focus styles without providing an equivalent visible indicator.

## Labels and name

- Form controls must have an associated `<label>` element or `aria-label`/`aria-labelledby`.
- Buttons and links must have descriptive text that makes sense out of context.
- Avoid using `placeholder` as the sole label for form fields.

## Contrast

- Text and text-like information: minimum 4.5:1 contrast ratio for normal text, 3:1 for large text (18pt+ or 14pt+ bold).
- UI components and graphical objects: minimum 3:1 contrast ratio.
- Large text is defined as 18pt (24px) or larger, or 14pt (18px) bold or larger.
- Use a contrast checker; do not rely on visual estimation alone.

## Non-color cues

- Do not use color alone to convey meaning. Required fields: use an asterisk (*) or text in addition to color. Errors: use text + icon + color. Status: use text labels or icons in addition to color cues.
- Links should be distinguishable from surrounding text under normal conditions (typically underline or sufficient contrast difference).

## Zoom and reflow

- Layout should reflow gracefully at 200% zoom without horizontal scrolling or loss of functionality.
- No content truncation or breaking of interactive elements at 200% zoom.
- Test on actual browsers/devices when possible.

## Text alternatives

- Informative images: provide meaningful alt text that conveys the same purpose or information.
- Decorative images: use `alt=""` (empty string) so assistive technology ignores them.
- Complex charts/graphs: provide a text summary or data table alternative.
- `title` attribute is not a substitute for accessible naming.

## Error prevention and recovery

- Provide clear, specific error messages that indicate the problem and how to fix it.
- Do not auto-submit forms without user consent.
- Confirm destructive actions with a clear dialog that describes the consequence.
- Use input formatting/validation to prevent common errors before submission.

## Inclusive considerations

- Design for a range of expertise levels; avoid assuming advanced technical knowledge.
- Provide sufficient touch target size: minimum 44×44px (Apple) or 48×48px (Google) recommended for interactive elements.
- Consider users with low vision, color blindness, motor limitations, and cognitive diversity.
- Test with real users when possible; if unavailable, use the guidance here as a minimum baseline.

## Last checked

- WCAG 2.2 Reference: https://www.w3.org/WAI/WCAG/2.2/
- Source last checked: December 2026.