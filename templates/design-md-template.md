# DESIGN.md — [Project Name]

> Single living design specification for the selected direction. Edit this file as the product evolves.
> Version: 1.0 · Date: YYYY-MM-DD · Direction: [A/B/C/hybrid name]

---

## 1. Direction & Rationale
- **Chosen direction:** [name]
- **Audience fit:** [why this direction fits the audience and industry]
- **Mood:** [2–3 concrete words, not hype]
- **Bespoke motif:** [one signature visual device derived from the actual product]
- **What we deliberately avoid:** No neons, no grids everywhere (no dotted/graph-paper backgrounds, no
  card-grid-everything), no glassmorphism, no gradient text, no fake social proof. [additional project-specific bans]

## 2. Product & Task Model
- **Goal:** [what the product helps the user accomplish]
- **Audience:** [who uses it, expertise level, device context]
- **Primary task:** [the single dominant call-to-action, unmistakable within 5 seconds above the fold; answers
  "what do I do next"]
- **Secondary tasks:** [ordered by frequency]
- **User flow:** 1. … → 2. … → 3. …
- **Success criteria:** [task completion + measurable quality checks]
- **[Assumption]:** [one plain line listing every inferred fact, with date]

## 3. Color System
| Role | Value | Usage | Contrast |
|---|---|---|---|
| Surface | `#…` | Dominant canvas | — |
| Surface raised | `#…` | Cards, panels | — |
| Ink | `#…` | Primary text | ≥ 4.5:1 on Surface |
| Ink muted | `#…` | Secondary text | ≥ 4.5:1 on Surface |
| Accent | `#…` | Primary action, subject-derived | ≥ 3:1 UI / 4.5:1 text |
| Border | `#…` | Hairline dividers | ≥ 3:1 where meaningful |
| Success / Warning / Error | `#…` | Semantic states + non-color cue | ≥ 3:1 |

- **Accent rationale:** [where this hue comes from in the product/brand/context]
- **Rules:** No neons, no default purple, no glow shadows, no gradient text.

## 4. Typography
| Role | Family | Size | Weight | Line-height | Tracking |
|---|---|---|---|---|---|
| Display | … | `clamp(…)` | … | … | `-0.0…em` |
| Heading | … | `clamp(…)` | … | … | … |
| Body | … | `1rem`–`1.125rem` | … | 1.5–1.65 | 0 |
| Label / Caption | … | `0.75rem`–`0.875rem` | … | 1.3 | `+0.08em` |
| Numeric | … (tabular) | … | … | … | 0 |

- **Measure:** 45–75 characters for body copy.
- **Pairing rationale:** [why these faces fit this audience]

## 5. Spacing & Layout
- **Spacing scale:** `--space-1: 4px`, `--space-2: 8px`, `--space-3: 12px`, `--space-4: 16px`, `--space-6: 24px`,
  `--space-8: 32px`, `--space-12: 48px`, `--space-16: 64px`, `--space-24: 96px`
- **Container:** `max-width: …px`, gutter `…px`
- **Column ratios:** [e.g. 7:5 asymmetric editorial, 8:4 functional]
- **Section rhythm:** [alternation of full-bleed / contained / compact]
- **Negative space:** [30–45% editorial / tighter for tools]
- **Mobile collapse:** [breakpoints and stacking order]

## 6. Composition Map
| # | Section | Job | Layout & focal point | Content | Interaction | Motion |
|---|---|---|---|---|---|---|
| 1 | Hero | … | … | … | … | Staggered entrance |
| 2 | … | … | … | … | … | Scroll reveal |

## 7. Motion System
| Layer | Behavior | Duration | Easing / spring | Reduced motion |
|---|---|---|---|---|
| Entrance | … | 500–700ms, 60–90ms stagger | `cubic-bezier(0.22,1,0.36,1)` / spring `260/26` | Instant, visible |
| Scroll | `whileInView`, once, `amount: 0.2` | 400–600ms | ease-out | Instant, visible |
| Interaction | hover lift / press / focus | 150–220ms | spring / ease-out | <50ms opacity |
| View transition | `AnimatePresence mode="wait"` | 200–320ms | ease-out | Instant |
| Signature moment | [one bespoke interaction] | … | … | Static equivalent |

- **Rule:** No fade-up on every section, no parallax on text, no scroll-jacking, no content hidden without JS.

## 8. Components & States
| Component | Default | Hover | Focus | Active | Disabled | Loading | Error | Empty |
|---|---|---|---|---|---|---|---|---|
| Primary button | … | … | … | … | … | … | … | — |
| Input | … | … | … | … | … | … | inline message | — |
| Card / module | … | … | … | … | — | skeleton | — | CTA state |
| Nav / overlay | … | … | … | … | … | — | — | — |

## 9. Functional Logic
- **State model:** [entities, local/global state, derived values]
- **Interactive flows:** [filter, search, form, modal, cart, booking, etc. with exact behavior]
- **Validation rules:** [fields, constraints, inline error wording]
- **Feedback:** [toast, inline confirmation, state transitions]
- **Edge cases:** [empty list, long input, network error, offline, rapid repeat clicks]

## 10. Content & Voice
- **Voice:** [3 concrete rules + one example sentence]
- **Key copy:** [h1, subhead, primary CTA, empty state, error state]
- **Imagery / icons:** [treatment, aspect ratios, single icon family, labeled stand-ins]
- **[Placeholder]:** [any stand-in content, labeled with date]

## 11. Accessibility & Responsive
- **Landmarks & headings:** [nav, main, footer, single h1, ordered hierarchy]
- **Keyboard:** [tab order, Escape, focus trap, shortcuts if any]
- **Contrast:** 4.5:1 normal / 3:1 large & UI; non-color cues on all states
- **Touch targets:** ≥ 44×44px
- **Breakpoints:** verified at 360 / 768 / 1024 / 1440px + 200% zoom, zero horizontal scroll
- **Reduced motion:** `prefers-reduced-motion` collapses all motion; all content visible, no hidden states

## 12. Implementation Plan
- **Stack:** React 19 + Vite + TypeScript + Tailwind CSS + `motion` (justification: …)
- **Structure:** `src/components/`, `src/hooks/`, `src/data/`, `assets/design-tokens.css`
- **Component inventory:** [named list mapped to section 8]
- **Commands:** `npm install`, `npm run dev`, `npm run build`
- **Verification:** build passes · primary flow tested · keyboard + focus · 360/768/1024/1440px · anti-slop scan clean
