# Continuation Decision Template

Use this template after the design critique and variant pick (Phases 6–7) to decide whether to proceed with implementation.

## Project context
- **Project name/feature:**
- **Date of variant pick:**
- **Chosen variant:** (A / B / C / hybrid)
- **Decision maker:**

## Decision prompt

> "The [chosen variant] design is ready. How would you like to proceed?
> [A] Generate implementation code (I'll select the stack)
> [B] Generate implementation code with a specific stack: __________
> [C] Export design assets + specs only (no code)
> [D] Stop here; keep the design artifact"

### Response: A / B / C / D

**If A or B:**
- Technology stack selected: ________________________________
- Stack justification (one paragraph, referencing at least 2 criteria from references/code-principles.md):
  _______________________________________________________________________________
  _______________________________________________________________________________
- Confirm you have read and agree to the code writing principles (references/code-principles.md): [ ] Yes

**If C:**
- Assets to export: [ ] design-tokens.css [ ] color-palette.md [ ] icons.svg [ ] font-pairings.md [ ] figma-specs.md [ ] index.html example

**If D:**
- [ ] Revise the design artifact
- [ ] Pause the project
- [ ] Terminate the design effort
- [ ] Other (specify): ________________________________

## Code principles agreement

- [ ] I have read and agree to the code writing principles in references/code-principles.md
- [ ] I understand that code must maintain design intent, accessibility, responsive behavior, and motion standards as documented

---

**Agent note:** Do not proceed to implementation (Phase 9) until this template is completed and the user has confirmed their choice.
