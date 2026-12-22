# Responsive Layouts

Guidance for layouts that reflow across devices and screen sizes.

## Breakpoints

Define breakpoints based on content, not device categories. Common starting points:

- **Small/mobile:** ≤ 640px (≈ 40em)
- **Medium/tablet:** ≥ 641px and ≤ 1024px (≈ 40–64em)
- **Large/desktop:** ≥ 1025px (≈ 64em+)

Adjust these based on where the layout breaks. Do not include breakpoints for every device; include them where the design genuinely needs to change.

## Grid system

- Use a flexible grid (percentage-based widths) with a maximum width for wide screens.
- Common starting: 12-column grid with gutters, collapsing to fewer columns on narrow screens.
- Gutters: consistent horizontal spacing; consider vertical rhythm as well.
- Columns should shrink and grow smoothly; avoid fixed pixel widths unless there is a strong reason.

## Content-first approach

1. Start with the narrowest screen (mobile-first).
2. Lay out content in a single column. Ask: "What is the essential content here? What can secondary?"
3. At the next breakpoint, ask: "What additional layout would help the user?" Add columns, sidebars, or wider blocks only when needed.
4. Continue upward. Stop when the layout is comfortable and no further changes are needed.

## Images and media

- `max-width: 100%; height: auto;` on all images and video so they never overflow their container.
- Use `srcset` and `sizes` for resolution-appropriate images when serving different image assets.
- Embedded content (iframes, maps) should have responsive containers (`aspect-ratio` or padding-hack).

## Horizontal overflow

- Check that no element introduces horizontal scrolling at normal zoom (100%) and at 200% zoom.
- Avoid fixed-width widgets, long unbroken strings, or UI that overflows on narrow screens.
- Use `overflow-x: hidden` only as a last resort; investigate the root cause first.

## Typographic rescaling

- Use `clamp(min, preferred, max)` for type sizes so text scales smoothly between breakpoints.
- Example: `font-size: clamp(1.25rem, 2vw, 1.875rem);` — scales between 20px and 30px as the viewport changes.
- Test line height and line length measure (45–90 characters per line is a comfortable range).

## Navigation

- Top-level horizontal navigation should collapse to a hamburger/vertical menu on narrow screens.
- Primary navigation links must be reachable and visible after collapse.
- Search and action buttons should remain accessible.

## Testing

- Resize the browser window fluidly from wide to narrow and back.
- Verify at key breakpoints and at unusual widths (e.g., 360px, 1440px).
- Check 200% zoom reflow (see references/accessibility-and-inclusive-design.md).
- No horizontal scrolling. No broken layout. No hidden interactive elements.

## Last checked

- Source last checked: December 2026.