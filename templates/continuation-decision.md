# Stack Decision Record

Use this only when the user overrides the default stack or asks to stop. In normal operation the agent states the
default in one plain line and proceeds — no approval questionnaire (rule R8, R14).

## Default (no action needed)

```
Building with React + Vite + TypeScript + Tailwind CSS + Motion.
Reply "stop" or name another stack to override.
```

## Override record (only if the user chooses differently)

- **Project:** ________________
- **Date:** ________________
- **Selected stack:** ________________
- **Reason / user instruction:** ________________
- **Stack justification** (one paragraph referencing at least 2 criteria from `references/code-principles.md`):
  _______________________________________________________________________________
- **Motion library for this stack:** ________________ (must still deliver the 4-layer motion system and
  `prefers-reduced-motion` support)
- **Assets adapted:** [ ] design-tokens.css [ ] color-palette.md [ ] icons.svg [ ] font-pairings.md [ ] figma-specs.md

## Stop record (only if the user says "stop")

- [ ] Save `DESIGN.md` and generated assets
- [ ] Pause without implementing
- [ ] Revise `DESIGN.md` before resuming

**Agent note:** Do not stop to ask for implementation approval. Proceed unless the user explicitly says "stop" or
names a different stack.
