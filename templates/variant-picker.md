# Variant Picker (in chat → one DESIGN.md)

Use this after the brief (rule R10). **Suggest variants in chat only.** Never write 3 separate variant `.md` files,
never build abandoned variants, and never auto-select silently without stating the choice.

## In-chat suggestion format

```
3 directions for [project]:

A) [name] — [one-line rationale]. [palette] · [typography character] · [composition] · [motion character]
B) [name] — [one-line rationale]. [palette] · [typography character] · [composition] · [motion character]
C) [name] — [one-line rationale]. [palette] · [typography character] · [composition] · [motion character]

Reply A, B, or C (or describe a hybrid). If you don't reply, I'll proceed with [recommended] and state it here.
```

Each direction must include a distinct visual language, composition, and motion character — not just three color
swaps of the same flat layout.

## Record the selection

- **Project:** ________________
- **Date:** ________________
- **User response:** A / B / C / hybrid / no reply (default stated plainly)
- **Selected direction:** ________________
- **Why it fits:** ________________

## Next step

Transform **only the selected direction** into one professional, editable `DESIGN.md` at the project root using the
sections defined in `SKILL.md` → "Variant selection → DESIGN.md". Then implement that direction in the real default
stack (React + Vite + TS + Tailwind + Motion) and verify the build and interactions.
