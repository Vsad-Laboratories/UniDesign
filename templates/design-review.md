# Design Review Template

Use this template to structure a design review. Keep feedback focused on high-impact issues first. Label assumptions and placeholders.

## Review context
- **Project/feature name:**
- **Review date:**
- **Reviewer:**
- **Design artifact being reviewed:** (link or description)
- **Goal of this review:** (e.g., "Validate task clarity before development," "Identify accessibility blockers," "Assess responsive behavior")

## Task clarity and information hierarchy
- Primary task unmistakable within 5 seconds: [ ] Yes / [ ] No / [ ] Unclear
- What the user should do next is obvious: [ ] Yes / [ ] No
- Key information visible without unnecessary scrolling: [ ] Yes / [ ] No
- Notes and improvements:

## Fit to product and audience
- Visual language matches industry and audience: [ ] Yes / [ ] No / [ ] Partial
- Tone and terminology appropriate for target users: [ ] Yes / [ ] No / [ ] Partial
- Assumptions about user expertise are reasonable: [ ] Yes / [ ] No / [ ] Partial
- Notes and improvements:

## Visual coherence and intentionality
- Design decisions have explicit rationale: [ ] Yes / [ ] No
- No trend-chasing elements without user benefit: [ ] Yes / [ ] No
- Component variation is intentional and consistent: [ ] Yes / [ ] No
- Notes and improvements:

## Responsive behavior
- Layout reflows gracefully at key breakpoints: [ ] Yes / [ ] No
- No horizontal scrolling at any width: [ ] Yes / [ ] No
- Interactive elements usable on narrow screens: [ ] Yes / [ ] No
- Notes and improvements:

## Accessibility and keyboard usability
- All functionality operable via keyboard: [ ] Yes / [ ] No
- Visible focus indicator present: [ ] Yes / [ ] No
- Form fields have labels (not placeholder-only): [ ] Yes / [ ] No
- Color not the only means of conveying meaning: [ ] Yes / [ ] No
- Contrast meets WCAG 2.2 AA minimums: [ ] Yes / [ ] No
- Notes and improvements:

## Interaction states and feedback
- All interactive elements have defined states: [ ] Yes / [ ] No
- Hover appropriate for input method: [ ] Yes / [ ] No
- Loading and error states clear and actionable: [ ] Yes / [ ] No
- Notes and improvements:

## Motion and reduced-motion
- Motion has purpose; no unnecessary decoration: [ ] Yes / [ ] No
- `prefers-reduced-motion` honored: [ ] Yes / [ ] No
- No flashing content in 3–55 Hz range: [ ] Yes / [ ] No
- Notes and improvements:

## Content quality
- All copy final or clearly marked as placeholder: [ ] Yes / [ ] No
- No invented facts, metrics, or customer claims: [ ] Yes / [ ] No
- Notes and improvements:

## Implementation feasibility
- Specifications complete and accurate: [ ] Yes / [ ] No
- Components align with existing design system: [ ] Yes / [ ] No / [ ] N/A
- New components documented: [ ] Yes / [ ] No / [ ] N/A
- Notes and improvements:

## Overall assessment
- **Highest-impact problems identified:** (list top 3–5 issues and why they matter)
- **Proposed improvements:** (brief descriptions of practical fixes)
- **Recommendation:** [ ] Approve / [ ] Approve with changes / [ ] Request major revision / [ ] Hold for redesign
- **Sign-off:** ________________________ Date: _______________

---

**Notes:** Use the prioritized checklist (references/design-critique-checklist.md) as the basis for this review. Address items from top (highest impact) to bottom before nitpicking visual details.