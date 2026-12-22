---
name: UniDesign
description: >
  A reusable AI-agent skill for designing, critiquing, planning, and implementing high-quality websites and user interfaces
  across many industries. The skill adapts to the product, audience, and constraints — not a one-size-fits-all visual style.
---

# UniDesign

A reusable AI-agent skill for designing, critiquing, planning, and implementing high-quality websites and user interfaces
 across many industries.

**When to activate this skill:** When an AI agent needs to design a new UI, critique an existing design, plan a website structure, or produce design artifacts (briefs, specs, reviews) for any industry or product type.

**What this skill provides:**
- A repeatable, context-sensitive design workflow that adapts to the product, audience, and constraints — not a one-size-fits-all visual style.
- Actionable guidance at every phase, from brief discovery through implementation handoff.
- Reference material on accessibility, motion, responsive layouts, interaction, and quality assurance.
- Concise templates for design briefs and design reviews.
- A prioritized checklist for design reviews that focuses on high-impact issues first.

**Core philosophy:** Understand the product, users, content, and constraints before choosing a visual direction. Adapt patterns to the industry and audience — never impose one style on every project. Avoid generic "AI-looking" defaults (gradients, glass effects, oversized heroes, excessive cards, trendy typography, animations) unless each serves a clear user purpose. Distinguish between visual concept, wireframe, design spec, and implementation deliverables. Clearly label assumptions and placeholders. When reference links are provided, extract patterns and principles, not pixel-perfect copies.

**Why this skill stands out:**
- It does not default to a single visual template. Each design decision is traced back to the product's users, industry, and constraints.
- It explicitly teaches the agent *when* and *why* to use (or avoid) common UI patterns, rather than prescribing a rigid recipe.
- It gives the user control at key decision points: whether to continue development, what stack to use, and how to handle local vs. deployed environments.
- It provides practical, reusable templates (brief, review, continuation decision) that agents and humans will actually use, not decorative documents that get ignored.
- It balances accessibility, responsive behavior, and motion as core requirements — not afterthoughts or checkboxes.
- It admits when it cannot determine something and asks the user, rather than inventing answers.

## Workflow

Follow this sequence for design tasks. For small or familiar tasks, skip steps that are not material.

### 1. Brief and constraint discovery
- Restate the project goal, primary audience, and primary task in your own words.
- Identify hard constraints: platform (web/mobile), existing brand guidelines, technical constraints, launch date, regulatory requirements.
- Identify soft constraints: preferred tone, competitor references, aspirational examples.
- **Reference links**: Collect any reference URLs the user wants the design to be inspired by — such as a website, an open source GitHub repo, a design system, or a competitor landing page. Gather 1–3 links maximum; more than that risks copying rather than adapting.
- Output: a concise brief summary, plus a list of reference links (each labeled with what aspect it exemplifies, e.g., "navigation pattern," "color palette," "hero section").

**How to handle reference links**:
- The agent should analyze the reference for *patterns and principles*, not for pixel-perfect copying.
- For each reference, note: what works well, what visual language it uses, what interaction patterns, what typography/color choices.
- Label each reference as "inspiration" or "pattern library," not as a template to reproduce.
- If the reference is a live website, check whether it is the user's own site (in which case, note what should change) or a competitor/external example (in which case, extract ideas without adopting their brand identity).
- Never invent product features, customer claims, metrics, or brand facts from a reference. Clearly label any assumptions extracted from references.

### 2. Audience, task, and success criteria
- Identify the target users, their expertise level, and primary/secondary tasks.
- Define success metrics if provided (conversion, completion rate, etc.) or state reasonable assumptions.
- Output: audience/task/success-criteria statement.

### 3. Information architecture and content hierarchy
- List existing or proposed content sections. Prioritize by user task frequency.
- Sketch a simple IA diagram or outline if the content is unfamiliar.
- Output: content hierarchy outline and IA sketch.

### 4. Visual direction and rationale
- Choose visual language based on industry, audience, and brand. Do not default to gradients, glass effects, oversized heroes, excessive cards, trendy typography, or standard SaaS layouts without reason.
- Define the visual rationale: why these choices serve the product and audience.
- Output: visual direction note with rationale.

### 5. Layout, typography, color, imagery, and component choices
- **Layout:** Use established conventions when they help users. Introduce novelty only when it improves clarity, identity, or task success. Account for content density, alignment, and visual rhythm.
- **Typography:** Select type scales and font families based on readability, hierarchy, and language support. Define type scale with sizes, line heights, and weights for headings and body. Do not prescribe one universal font or scale.
- **Color:** Define color roles (background, surface, primary, secondary, error, success, disabled) based on the product’s needs. Ensure contrast ratio of at least 4.5:1 for normal text and 3:1 for large text per WCAG 2.2 AA. Use color-independent cues. Do not prescribe one universal palette.
- **Imagery and icons:** Avoid irrelevant stock imagery and decorative clutter. Use icons that are meaningful and consistent. Label placeholders.
- **Components:** Reuse existing component patterns from the project when available. Introduce consistency that serves the product, not consistency for its own sake. Label which components are new and which are adapted.
- Output: layout sketch, typography scale, color role definitions, component list.

### 6. Responsive behavior
- Define how the layout reflows at key breakpoints (mobile, tablet, desktop, wide). Account for content changes, zoom (100–400%), and narrow screens.
- Test: ask "does this reflow gracefully without horizontal scrolling or loss of functionality?" If no, revise.
- Output: responsive breakpoints and reflow notes.

### 7. Interaction states and feedback
- Define states for interactive elements: focus, hover, active, disabled, loading, visited/unchecked.
- Provide visible focus indicators (minimum 3:1 contrast against surrounding content). Do not remove or make focus invisible.
- Output: interaction-state descriptions and visual specs.

### 8. Motion and transition decisions
- Define motion purpose: guide attention, confirm actions, illustrate relationships, or decorate.
- Set duration and easing criteria: keep motion subtle and purposeful. Honor `prefers-reduced-motion` by offering a static alternative or reducing motion to essential feedback only.
- Avoid flashing or persistent movement that could cause discomfort.
- Motion must not be necessary to understand or operate the interface.
- Output: motion policy and transition specs.

### 9. Accessibility review
- Semantic structure: use heading hierarchy (h1–h6) correctly, landmark regions (nav, main, article, aside), and meaningful order.
- Keyboard operation: all functionality reachable via Tab, logical focus order, Escape to dismiss modals/drawers.
- Visible focus: outlined or otherwise distinguished focus state (3:1 contrast minimum).
- Labels: form fields have associated `<label>` or `aria-label`; buttons have descriptive text.
- Contrast: 4.5:1 minimum for normal text, 3:1 for large text and UI components (WCAG 2.2 AA).
- Non-color cues: do not rely on color alone to convey meaning (required/error, status, etc.).
- Zoom/reflow: layout reflows at 200% zoom without loss of functionality or content truncation.
- Text alternatives: meaningful alt text for informative images; decorative images have empty alt attribute.
- Output: accessibility audit notes with specific fixes.

### 10. Design critique and refinement
- Run the design through the prioritized checklist (see Section 6).
- Identify highest-impact problems first. Explain why they matter and propose practical improvements.
- Before nitpicking visual details, confirm that task clarity, accessibility, and responsive behavior are sound.
- Output: revised design artifacts and a short critique summary.

### 11. Implementation decision and continuation

**Before proceeding, the agent must ask the user:**

> "Do you want to continue developing the UI according to the produced artifact? Respond with yes/no. If yes, confirm the technology stack or let me select one based on the evaluation checklist."

- **If user says No**: Stop here. Confirm whether to revise the artifact, pause, or terminate. Do not auto-proceed.
- **If user says Yes**: Proceed to the technology evaluation and implementation handoff below.

### 11.1 Technology evaluation (if user approves continuation)

Run the technology evaluation checklist (see references/code-principles.md). Document the stack justification in one paragraph, referencing at least 2 criteria (project requirements, team expertise, performance needs, scalability, ecosystem, budget/timeline).

Output: Selected stack with justification.

### 11.2 Implementation handoff (if user approves continuation and stack is selected)

- Provide design specifications: type scales, color values, spacing, component dimensions, interaction states, and motion notes.
- Reference the code writing principles from references/code-principles.md — ensure every code decision traces back to the approved design artifact.
- Stack-specific setup: project scaffolding (Vite, Create React App, Svelte template, etc.), component boilerplate, CSS architecture setup (BEM, CSS Modules, Tailwind config), state management starter.
- Provide a minimal working example of the primary component(s) to validate the stack and design translation.
- If the project uses a design system, reference existing tokens and document any new ones.
- Output: Implementation start kit with specs, stack justification, and minimal running example.

### 12. Final quality check

- Confirm all prior steps are complete. Verify that the deliverable matches the user's request (visual concept, wireframe, spec, implementation start kit, etc.).
- Check for contradictory assumptions, unlabeled placeholders, or invented content.
- Verify that code follows the code writing principles (references/code-principles.md) — especially accessibility, responsive behavior, motion, and state management.
- Output: final design artifact and confirmation it meets the request, or implementation start kit ready for development.

### 13. Local development and deployment decision (after implementation)

After the implementation start kit is ready, the agent must ask the user:

> "The project UI is now developed. How would you like to proceed?
> - [A] Run the development server locally for viewing the UI: `npm run dev` / `pnpm dev` / `yarn dev`
> - [B] Deploy to a hosting platform: I can scan for connected MCPs (Vercel, Cloudflare Pages, Netlify, etc.) or you can specify a target. Which platform do you prefer, or would you like me to check available options?
> - [C] Skip local server and deployment for now; the code is ready in the codebase.

- **If user chooses [A]**: Provide the exact development server command for the selected stack (Vite: `npm run dev`, Create React App: `npm start`, Svelte: `npm run dev`, etc.). Open the local URL (typically http://localhost:5173 or http://localhost:3000) in the default browser. Note: do not commit or push unless user explicitly approves.
- **If user chooses [B]**: 
  - Scan the project directory and recognized MCP configurations (look for `vercel.json`, `cloudflare-wrangler.json`, `netlify.toml`, or connected platform credentials).
  - Present the available platforms found: "I found MCP configurations for Vercel and Cloudflare Pages. Which would you like to deploy to?"
  - If the user specifies a different platform, provide the deployment command/configuration for that platform.
  - After deployment, provide the live URL.
- **If user chooses [C]**: Codebase is left as-is. No server started, no deployment performed. Document this decision in the final quality check output.

**Lightweight documentation guideline**: Only create or modify documents that serve a clear purpose (e.g., README with install/use commands, a `.gitignore` update if needed, or a brief `DEPLOYMENT.md` if the user requests it). Do not generate excessive docs, component libraries, or README-overrides unless the user explicitly asks. The code itself should be self-documenting where possible (good variable names, semantic HTML, accessible components).

Output: User's choice documented, development server started if requested, or deployment initiated to the chosen platform, or confirmation that no action was taken.

## Using the reference files

Each reference file in `references/` contains detailed guidance on a specific topic. Link to them from your work as needed. All relative paths in this skill resolve to files within this skill folder.

- `references/design-process.md` – Detailed design-process steps and considerations.
- `references/accessibility-and-inclusive-design.md` – Accessible design patterns, WCAG guidance, and inclusive considerations.
- `references/interaction-and-motion.md` – Interaction states, motion policy, reduced-motion, and animation decisions.
- `references/responsive-layouts.md` – Responsive grid strategies, breakpoints, and reflow patterns.
- `references/design-systems-and-components.md` – Component consistency, adapting from design systems, and building new components.
- `references/code-principles.md` – Code writing principles, stack selection, and implementation handoff guidance.
- `references/design-critique-checklist.md` – The prioritized design-review checklist.
- `references/quality-assurance.md` – Final quality checks and sign-off criteria.

## Templates

- `templates/design-brief.md` – Template for capturing project brief and constraints.
- `templates/design-review.md` – Template for structured design reviews.
- `templates/continuation-decision.md` – Template for deciding whether to continue UI development after design critique. Includes yes/no decision, stack confirmation, and code principles agreement.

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

### Usage

After installation, activate the skill in your AI agent context. The skill is invoked by referencing its name:

```
Use this skill to design a new UI for a [industry/product type]
```

Or, from the command line if `skill.sh` is set up:

```bash
skill use UniDesign
```

## Using this skill

To use this skill, start by reading `SKILL.md`, then consult the reference files and templates as needed for the task at hand. The workflow covers 12 phases from brief discovery through final quality check, adapting to the product, audience, and constraints — not a one-size-fits-all visual style.