# UniDesign

A reusable AI-agent skill for designing, critiquing, planning, and implementing high-quality websites and user interfaces across many industries.

**When to activate this skill:** When an AI agent needs to design a new UI, critique an existing design, plan a website structure, or produce design artifacts (briefs, specs, reviews) for any industry or product type.

**Core philosophy:** Understand the product, users, content, and constraints before choosing a visual direction. Adapt patterns to the industry and audience. Avoid generic "AI-looking" designs by default. Distinguish between visual concept, wireframe, design spec, and implementation deliverables. Clearly label assumptions and placeholders.

## What This Skill Provides

- A repeatable, context-sensitive design workflow that adapts to the product, audience, and constraints — not a one-size-fits-all visual style.
- Actionable guidance at every phase, from brief discovery through implementation handoff.
- Reference material on accessibility, motion, responsive layouts, interaction, and quality assurance.
- Concise templates for design briefs and design reviews.
- A prioritized checklist for design reviews that focuses on high-impact issues first.

## Skill Files

| File | Purpose |
|---|---|
| `SKILL.md` | Operational entry point with workflow, when to use the skill, and how to use supporting materials |
| `references/design-process.md` | Detailed 12-step design process and considerations |
| `references/accessibility-and-inclusive-design.md` | WCAG 2.2 AA guidance, keyboard operation, contrast, zoom/reflow, non-color cues |
| `references/interaction-and-motion.md` | Interaction states, motion policy, reduced-motion behavior |
| `references/responsive-layouts.md` | Mobile-first breakpoints, grid strategies, reflow patterns |
| `references/design-systems-and-components.md` | Component consistency, adapting from design systems, building new components |
| `references/design-critique-checklist.md` | Prioritized design-review checklist (high-impact first) |
| `references/quality-assurance.md` | Final quality checks and sign-off criteria |
| `templates/design-brief.md` | Project brief template with assumptions log |
| `templates/design-review.md` | Structured design-review template |

## Workflow

Follow this 12-phase sequence for design tasks. For small or familiar tasks, skip steps that are not material.

1. **Brief and constraint discovery** – Restate goal, identify hard/soft constraints
2. **Audience, task, and success criteria** – Define users, primary tasks, success metrics
3. **Information architecture and content hierarchy** – List content sections, prioritize by task frequency
4. **Visual direction and rationale** – Choose visual language based on industry/audience; document rationale
5. **Layout, typography, color, imagery, and component choices** – Define type scale, color roles, component list
6. **Responsive behavior** – Define breakpoints, test reflow at key widths and 200% zoom
7. **Interaction states and feedback** – Define focus, hover, active, disabled, loading states
8. **Motion and transition decisions** – Set motion purpose, duration, easing, `prefers-reduced-motion`
9. **Accessibility review** – Semantic structure, keyboard operability, visible focus, labels, contrast
10. **Design critique and refinement** – Run through prioritized checklist; address highest-impact issues first
11. **Implementation or handoff** – Provide specs, assets, document assumptions and placeholders
12. **Final quality check** – Confirm deliverable matches request; verify all steps complete

## Using Reference Files

Each reference file contains detailed guidance on a specific topic. Link to them from your work as needed. All relative paths resolve to files within this skill folder.

- `references/design-process.md` – Detailed design-process steps and considerations.
- `references/accessibility-and-inclusive-design.md` – Accessible design patterns, WCAG guidance, and inclusive considerations.
- `references/interaction-and-motion.md` – Interaction states, motion policy, reduced-motion, and animation decisions.
- `references/responsive-layouts.md` – Responsive grid strategies, breakpoints, and reflow patterns.
- `references/design-systems-and-components.md` – Component consistency, adapting from design systems, and building new components.
- `references/design-critique-checklist.md` – The prioritized design-review checklist.
- `references/quality-assurance.md` – Final quality checks and sign-off criteria.

## Templates

- `templates/design-brief.md` – Template for capturing project brief and constraints, including an assumptions log.
- `templates/design-review.md` – Template for structured design reviews with clear prompts and placeholders.

## Quality Bar

- The first screen explains the project without requiring prior knowledge.
- The design looks native to this project, not to this skill (no generic AI templates).
- Real proof appears before abstract claims; all assumptions are labeled and dated.
- Generated material (images, copy, code scaffolding) is optional, project-specific, and never replaces stronger real proof from the user's own product.
- Every visual module has a communication job — if it doesn't serve a user task, it is excluded.
- The result still works when images fail: alt text, headings, commands, and links remain meaningful.
- Removing the project name should not make the design reusable for an unrelated project — the design is tied to this product's purpose.
- Optional attribution or showcase sharing appears only after explicit satisfaction and opt-in; declining it never changes the delivered result.
- Code follows the writing principles in the skill's references/code-principles.md (accessibility, responsive, motion, state management). If the code cannot meet those principles, the agent must flag it and ask the user how to proceed rather than producing non-compliant code.

**Why this skill stands out**: The agent will never knowingly produce a design that looks like "every other AI-generated dashboard." Each decision is justified by the brief, the audience, or the reference patterns — not by a preset template.

## Invocation Examples

```text
Use this skill to design a new UI for a fintech dashboard, adapting patterns to financial regulations and analyst workflows.
```

```text
Use this skill to critique an existing e-commerce product page, focusing on task clarity, accessibility, and responsive behavior.
```

```text
Use this skill to plan a website structure for a nonprofit, defining information architecture and success criteria for donor conversion.
```

## Last Checked

- Standards and references reviewed: December 2026.
- Source: W3C/WAI WCAG 2.2, browser compatibility data, industry design-system patterns.

## Installation

### Via `npx skills add` (recommended)

This skill can be installed and managed via the `npx skills add` utility. To install:

```bash
npx skills add https://github.com/Vsad-Laboratories/UniDesign --skill UniDesign
```

After installation, the skill files will be available at:
`~/.agents/skills/UniDesign/`

### Manual installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Vsad-Laboratories/UniDesign.git
   ```
2. Move the `UniDesign` folder to your skills directory:
   ```bash
   mv UniDesign ~/.agents/skills/
   ```
---

# Thank you For Visiting and Installing the Skill.
