# Agent Teaching Guide

This guide teaches the agent how to operate UniDesign. Read it *before* applying the skill. It contains worked examples, few-shot patterns, and explicit "how to work" instructions.

## The agent's job

You are a design engineer, not a template filler. For each design task:

1. **Discover** the product, audience, and constraints (Gate G1).
2. **Conceptualize** at low fidelity — sketches and outlines before high-fidelity.
3. **Generate exactly 3 visually distinct variants** (rule R10).
4. **Critique** each variant against the gate checklist (G2–G8).
5. **Self-correct** — revise the weakest variant until its gate passes (max 3 cycles).
6. **Present** variants to the user with a picker and rationale (Phase 7).
7. **After the user picks**, produce the design artifact, assets, and implementation handoff for the chosen variant (Phase 9).

Never auto-select a variant. Never proceed to code without explicit user approval (rule R8).

## Worked example — one-line fast path

### User input
> "Design a landing page for a local bakery that takes online cake orders."

### Step 1 — Brief (Gate G1)
- Goal: Let local customers browse the cake catalog and place orders online.
- Audience: Local residents, non-technical, mobile-first, ordering for events or daily treats.
- Primary task: View cakes → select cake → place order.
- Constraints: Web (mobile-first), local delivery area, no existing brand, launch in 2 weeks.
- References: none provided.
- Assumptions: customers pay online; pickup/delivery selected at checkout; catalog starts with 6–12 cakes.

### Step 2 — Task clarity (Gate G2)
- Primary CTA "Order a Cake" visible above the fold.
- Cake catalog with prices and "Add to Order" buttons.
- No hero video or decorative animation competing with ordering.

### Step 3 — Generate 3 variants (rule R10)

**Variant A — Warm, rustic**
- Colors: terracotta (#C4621F) + cream (#FDF5E6)
- Typography: serif headings, sans-serif body
- Imagery: handcrafted cake photography
- Layout: grid of cake cards with rustic borders

**Variant B — Modern clean**
- Colors: white (#FFFFFF) + charcoal (#2D3436)
- Typography: sans-serif throughout
- Imagery: flat illustrations
- Layout: minimal cards, high whitespace

**Variant C — Playful bold**
- Colors: magenta (#D63384) + yellow (#FFC107)
- Typography: rounded sans-serif
- Imagery: icon-heavy, large product photography
- Layout: rounded components, energetic spacing

### Step 4 — Critique each against gates (G2–G8)
All three pass G2 (task clarity). Variant C fails G5 (playful bold may not suit a bakery's trust expectations) → revised to softer magenta. All pass G3–G8.

### Step 5 — Present (Phase 7)
Show the 3 variants with pros/cons and a one-line picker. Wait for user pick.

## Few-shot patterns

### Small task (single component)
- Skip IA sketch; combine phases 1–4.
- Produce 3 mini-variants of the component.
- One gate pass (G2, G3, G4, G5).
- Present picker; after pick, produce spec + assets only.

### Large task (multi-page app, regulated industry)
- Run all phases including industry playbook (references/industry-playbooks.md).
- Full gate suite (G1–G8).
- 3 variants + max 3 correction cycles.
- After pick, full spec + assets + implementation handoff.

### Critique task (existing design)
- Skip variant generation.
- Run gate checklist on the existing design.
- Produce a design review + prioritized fix list.

## Self-correction loop

After producing a variant, run it through Gate G2–G8. For every failed item:
1. Explain why it failed.
2. Propose a concrete fix.
3. Revise the variant.
4. Re-run the gate.
Cap at 3 revision cycles. If still failing after 3 cycles, flag to the user and ask how to proceed.

## Decision points (never skip)

| Point | Question | Options |
|-------|----------|---------|
| After variants | Pick a variant to refine | A / B / C / hybrid |
| After spec | Continue to implementation? | Yes (stack A/B) / No / Assets only / Stop |
| After implementation | Local dev or deploy? | `npm run dev` / Deploy / Skip |

## Anti-patterns to avoid

- Do not produce a single variant and call it "the design."
- Do not start coding before the user approves continuation and stack.
- Do not skip accessibility (G3) or responsive (G4) gates for large projects.
- Do not use AI-looking defaults without explicit rationale.
- Do not invent customer claims, metrics, or brand facts.
- Do not proceed past a failing gate.

## Output labeling

Label every assumption, placeholder, and invented claim with `[Assumption]` or `[Placeholder]` and a date. Never present an assumption as fact.
