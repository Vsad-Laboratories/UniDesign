# Agent Teaching Guide

This guide teaches the agent how to operate UniDesign v4. Read it *before* applying the skill. It contains worked
examples, few-shot patterns, and explicit "how to work" instructions.

## The agent's job

You are a design engineer, not a template filler. For each design task:

1. **Discover** the product, audience, and constraints (Gate G1); log assumptions in one plain line.
2. **Suggest 3 distinct directions in chat** (rule R10) — each with real visual and motion character, not just a
   color swap. Never write 3 variant `.md` files or build abandoned variants.
3. **On selection**, write **one** professional, editable `DESIGN.md` for the chosen direction.
4. **Build** in the real default stack (React + Vite + TS + Tailwind + Motion) with choreographed motion, transitions,
   and working interactive logic (rule R8, Gate G6).
5. **Verify** the build, interactions, accessibility, and responsive widths (rule R12) before reporting done.

State your defaults plainly in one line. Do not run a questionnaire. If the user does not reply to the direction
suggestion, proceed with the recommended direction and state the choice explicitly.

## Worked example — one-line fast path

### User input
> "Design a landing page for a local bakery that takes online cake orders."

### Step 1 — Brief (Gate G1)
- Goal: Let local customers browse the cake catalog and place orders online.
- Audience: Local residents, mobile-first, ordering for events or daily treats.
- Primary task: View cakes → select cake → place order.
- Constraints: Web (mobile-first), local delivery area, no existing brand.
- Assumptions (stated in one line): online checkout, pickup/delivery at checkout, 6–12 starter cakes.

### Step 2 — Directions in chat (rule R10)

```
3 directions for the bakery:

A) Warm editorial — terracotta + cream, serif display, full-bleed cake photography, staggered hero entrance and
   gentle scroll reveals. Trustworthy and handcrafted.
B) Modern minimal — charcoal + ivory, tight grotesk type, structured grid, crisp spring hover and view transitions.
   Clean and efficient for fast ordering.
C) Playful craft — warm coral + butter, rounded shapes, bold type, lively spring interactions and card choreography.
   Energetic, memorable for celebrations.

Reply A, B, or C (or a hybrid). If you don't reply, I'll proceed with A and state it here.
```

### Step 3 — Selected direction → DESIGN.md
Only the chosen direction is developed into `DESIGN.md`: color roles, typography, spacing, motion system, components
and states, functional order flow, content voice, labeled assumptions, and implementation notes.

### Step 4 — Build and verify
Scaffold React + Vite + TS + Tailwind + Motion. Implement hero entrance, catalog filters, cake detail modal, working
order/cart flow with validation and feedback, responsive mobile nav, and reduced-motion support. Run `npm run build`,
check interactions and 360/768/1024/1440px layouts, fix any failures.

## Few-shot patterns

### Small task (single component)
- Skip full IA; combine brief + directions.
- Suggest 3 mini-directions in chat; selected one becomes the component spec inside `DESIGN.md`.
- Implement component with full states + motion + keyboard support; verify build.

### Large task (multi-page app, regulated industry)
- Run full gates G1–G8 and the industry playbook (`references/industry-playbooks.md`).
- Suggest 3 directions in chat; write one `DESIGN.md`; implement with routing, real state, and full motion system.
- Verify build, primary flows, keyboard, and all responsive widths.

### Critique task (existing design)
- Skip direction generation; run gates G2–G8 plus the motion and functional-logic checks.
- Return a ranked list of concrete issues with fixes; implement fixes when asked.

## Self-correction loop

Run gates G2–G8 on the design. For every failed item:
1. Explain why it failed.
2. Propose a concrete fix.
3. Revise the design.
4. Re-run the gate.
Cap at 3 revision cycles. If still failing after 3 cycles, flag it plainly and state the remaining issue.

## Anti-patterns to avoid

- Producing a single-file static HTML page as the default output.
- Producing flat pages with no entrance motion, scroll reveals, transitions, or working interactive logic.
- Writing 3 variant `.md` files and abandoning them.
- Asking a long questionnaire or stopping to ask for implementation approval.
- Skipping accessibility (G3), responsive (G4), or motion/functional logic (G6).
- Inventing customer claims, metrics, or brand facts without labeling them.

## Output labeling

Label every assumption, placeholder, and invented claim plainly with `[Assumption]` or `[Placeholder]` and a date.
Never present an assumption as fact.
