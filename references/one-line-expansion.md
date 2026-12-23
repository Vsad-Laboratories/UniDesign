# One-Line → Full Spec Expansion Contract

A single line of input must expand into a complete, production-ready `DESIGN.md` (100+ lines) and a runnable
implementation — **without a questionnaire**. This document defines exactly how.

## The contract

Input: `Test a local bakery ordering page` or `Use this skill to design a clinic appointment system`.

Output, automatically and without asking:
1. One-line brief summary + one-line labeled assumptions.
2. Three distinct directions suggested **in chat** (A/B/C) with visual + motion character.
3. On selection — or after one turn with no reply, stating the recommended default plainly — a single `DESIGN.md`
   with **all 12 mandatory sections** below (target 100–160 lines).
4. A runnable React + Vite + TS + Tailwind + Motion implementation following `DESIGN.md`.
5. Build + interaction + responsive verification, then a short plain report.

## Step 1 — Parse the one line

Extract every signal present:
- **Subject / product**: what is being built
- **Industry**: map to `references/industry-playbooks.md`
- **Intent / action**: ordering, booking, dashboard, donating, browsing, learning, etc.
- **Audience**: infer from subject; if ambiguous, state the assumption
- **Constraints**: any named platform, brand, compliance, or stack
- **Tone**: explicit or inferred from subject

Anything missing gets a **sensible, stated default** — never a question.

## Step 2 — Auto-derive the full brief

| Field | Derivation rule |
|---|---|
| Goal | The primary verb from the intent + the subject |
| Primary task | The single most important user action, visible above the fold |
| Audience | Industry playbook default, refined by subject |
| Success criteria | Completion of primary task + zero accessibility/responsive failures |
| Constraints | Named constraints + sensible web defaults (mobile-first, WCAG 2.2 AA, modern browsers) |
| Assumptions | One plain line listing every inferred fact, labeled `[Assumption]` |
| Visual direction | Three genuinely distinct directions from `references/next-gen-craft.md` + `references/anti-slop.md` |

## Step 3 — Direction generation rules (chat, 3 only)

The 3 directions must differ in **composition, typography, and motion character**, not just color:
- **A — Editorial / grounded**: asymmetric composition, expressive serif or characterful sans, restrained accent,
  measured staggered entrances. Default for culture, food, lifestyle, hospitality, publishing, crafts.
- **B — Precision / structured**: tight grid where functionally justified, grotesk + mono numerals, crisp spring
  micro-interactions, minimal decoration. Default for fintech, SaaS, healthcare, tools, dashboards.
- **C — Distinctive / expressive**: bold typographic scale, one bespoke motif, coordinated signature motion,
  strong contrast without neon. Default for launches, events, gaming-adjacent, creative studios, products with personality.

Every direction must pass the anti-slop scan (`references/anti-slop.md`) before being suggested. Recommend one with a
one-line reason; if the user does not reply, proceed with it and state the choice plainly.

## Step 4 — Mandatory DESIGN.md structure (12 sections)

Write **one** `DESIGN.md` at the project root. Every section is required; do not leave placeholders.

1. **Direction & Rationale** — chosen direction, audience fit, one-line mood, what makes it distinctive, named
   bespoke motif.
2. **Product & Task Model** — goal, audience, primary task, secondary tasks, user flow (numbered steps), success
   criteria, labeled assumptions.
3. **Color System** — dominant surface, ink, restrained subject-derived accent, neutral border, semantic states;
   HEX values + WCAG contrast ratios; explicit "no neon / no default purple" note.
4. **Typography** — display face, body face, optional mono; fluid type scale with `clamp()` values; weights,
   tracking, line-height, measure, tabular numerals rule.
5. **Spacing & Layout** — spacing scale, container widths, column ratios, section rhythm (density alternation),
   negative-space ratio, mobile collapse rules.
6. **Composition Map** — screen-by-screen / section-by-section breakdown: purpose, layout, focal point, primary
   content, interactive behavior, motion treatment.
7. **Motion System** — entrance choreography (durations, stagger, easing/spring params), scroll reveals, hover/press
   specs, view/modal/drawer transitions, signature moment, `prefers-reduced-motion` behavior.
8. **Components & States** — buttons, inputs, cards, nav, overlays, feedback; default/hover/focus/active/disabled/
   loading/error/empty specs with exact tokens and motion.
9. **Functional Logic** — state model, data shape, validation rules, interactive flows, persistence if meaningful,
   error handling, edge cases (empty, long input, offline).
10. **Content & Voice** — voice rules, copy examples for key screens, image/icon treatment, labeled stand-in content.
11. **Accessibility & Responsive** — landmarks, heading order, keyboard flows, focus management, contrast verification,
    touch targets, breakpoint behavior at 360/768/1024/1440px and 200% zoom.
12. **Implementation Plan** — stack justification, file structure, animation library, component inventory, build and
    verification commands, anti-slop sign-off checklist.

Target length: 100–160 lines of concrete, project-specific specification. Generic filler is not allowed — every
value must be chosen for this project.

## Step 5 — Anti-slop gate before building

Run `references/anti-slop.md` on `DESIGN.md`. If any banned pattern appears, replace it before implementation.

## Step 6 — Build, then verify

Implement the full spec in the default real stack, then verify:
- `npm run build` succeeds
- Primary interactive flow works end-to-end
- Motion layers present and reduced-motion collapses cleanly
- No horizontal scroll at 360/768/1024/1440px
- One `DESIGN.md`, no abandoned variant files

## Autopilot summary (the entire one-line flow)

```
one line → parse → auto-fill brief + assumptions → 3 anti-slop directions in chat
→ selected direction (or stated default after one turn) → 12-section DESIGN.md (100+ lines)
→ real animated framework build → build + interaction + responsive verification → short plain report
```

No questionnaire. No multiple spec files. No static HTML dump.
