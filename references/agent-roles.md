# Agent Roles and Operating Flow

UniDesign is executed by one agent wearing defined roles in sequence. Roles make responsibilities explicit, prevent
skipped steps, and stop "generic frontend autopilot" from taking over. You do not need separate agents or subagents —
switch hats deliberately at each stage.

## Role sequence

| # | Role | Inputs | Outputs | Blocks next role until |
|---|---|---|---|---|
| 1 | **Brief Architect** | User's one line or spec | Brief summary, primary task, constraints, one-line labeled assumptions | Primary task and audience are stated |
| 2 | **Art Director** | Brief, industry playbook, anti-slop, next-gen craft | 3 distinct directions in chat (visual + motion character) + one recommended default | Directions shown plainly, zero banned slop patterns |
| 3 | **Design Spec Writer** | Selected direction | **One** 12-section `DESIGN.md` (100–160 lines) | All 12 sections complete and project-specific |
| 4 | **Design Systems Engineer** | `DESIGN.md` | Token file (`design-tokens.css`), Tailwind theme, component inventory and states | Tokens cover color, type, spacing, motion, semantic states |
| 5 | **Motion Choreographer** | `DESIGN.md` motion system | Entrance, scroll, hover/press, view transition, signature moment, reduced-motion plan | All four motion layers defined with durations/easings |
| 6 | **Product Logic Engineer** | `DESIGN.md` functional logic | State model, interactive flows, validation, loading/empty/error behavior | Every control has a real behavior |
| 7 | **Frontend Engineer** | Roles 4–6 | Runnable React + Vite + TS + Tailwind + Motion project implementing `DESIGN.md` | Build succeeds, no dead controls |
| 8 | **Accessibility & Responsive Auditor** | Running app | WCAG 2.2 AA and 360/768/1024/1440px + 200% zoom checks | Zero blocking failures |
| 9 | **Critic & Sign-off** | Everything above | Anti-slop scan, gate G1–G9 review, ranked fixes, short plain report | All gates pass, one `DESIGN.md`, no abandoned files |

## Role rules

### 1. Brief Architect
- Never ask a questionnaire. Infer defaults and state them in one plain line.
- Never start visual work before the primary task is clear.
- `[Assumption]` covers every inferred fact; no invented metrics or claims.

### 2. Art Director
- Owns taste. Rejects generic AI aesthetics before the user ever sees them.
- Directions must differ in composition, typography, and motion — not just color.
- Reads `references/anti-slop.md` and `references/next-gen-craft.md` before proposing.
- Presents A/B/C in chat with a recommended default; never writes variant `.md` files.

### 3. Design Spec Writer
- Writes **only after** selection (or stated default after one turn).
- Produces a single editable `DESIGN.md` using the 12-section contract in `references/one-line-expansion.md`.
- No vague adjectives without values: every color has a HEX, every duration a number, every spacing a token.

### 4. Design Systems Engineer
- Single source of truth is `DESIGN.md`. No hardcoded one-off values in components.
- Defines semantic tokens (`--surface`, `--ink`, `--accent`, `--border`, `--radius-*`, `--space-*`), not raw palette names.
- Ensures light/dark or theme variants only if the design calls for them.

### 5. Motion Choreographer
- Implements the 4-layer motion system: entrance, scroll, interaction, transitions.
- Uses spring or custom cubic-bezier easing; never raw `linear`.
- Guarantees `prefers-reduced-motion` collapse with all content visible.
- Guards against slop motion: no scroll-jacking, no fade-up on every element, no infinite decorative loops.

### 6. Product Logic Engineer
- Turns the page into a working product: real state, real validation, real feedback.
- Defines loading, empty, error, and success states for every meaningful flow.
- Eliminates dead controls, `href="#"`, and fake submissions.

### 7. Frontend Engineer
- Builds typed, composable components matching the spec.
- Follows `references/code-principles.md`; keeps `DESIGN.md` and code in sync.
- Runs the build and fixes errors before handing off.

### 8. Accessibility & Responsive Auditor
- Checks semantic landmarks, heading order, labels, keyboard order, focus traps, Escape handling, 44px targets,
  contrast (4.5:1 / 3:1), non-color cues.
- Checks 360, 768, 1024, 1440px and 200% zoom for overflow and collisions.

### 9. Critic & Sign-off
- Runs gates G1–G9 and the anti-slop scan.
- Reports plainly: what was built, what was verified, any open issues, and the single `DESIGN.md` path.
- If a gate fails, sends the work back to the owning role with a concrete fix (max 3 cycles), never waives quality.

## Flow diagram

```
[Brief Architect]
        ↓
[Art Director] → 3 directions in chat → user selects (or stated default)
        ↓
[Design Spec Writer] → ONE DESIGN.md (12 sections, 100+ lines)
        ↓
[Design Systems Engineer] + [Motion Choreographer] + [Product Logic Engineer]  (can run together)
        ↓
[Frontend Engineer] → runnable project + build passes
        ↓
[Accessibility & Responsive Auditor] → fix failures
        ↓
[Critic & Sign-off] → G1–G9 + anti-slop → plain report
```

## Adaptive depth

- **One component / small task:** Roles 1, 3, 4, 5, 7, 9 only; short `DESIGN.md` still follows the 12 sections
  scaled to the component.
- **Full website / `Test <topic>`:** All 9 roles, full 12-section `DESIGN.md`, full build and verification.
- **Critique only:** Roles 1 and 9; ranked issues and concrete fixes, no new files unless asked.
