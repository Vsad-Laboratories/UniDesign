# Code Writing Principles and Stack Selection

Guidance for AI agents on writing code, selecting technology stacks, and implementing designs with proper principles.

## When to Activate This Phase

This phase activates once `DESIGN.md` is written for the selected direction. The agent proceeds to implementation
automatically using the default stack (R8) unless the user says "stop" or names a different stack. Do not stop to ask
for approval — state the chosen stack in one plain line and build.

## Code Writing Principles

### 1. Maintain Design Intent
- Every code decision should trace back to the approved design artifact.
- If implementation deviates from design without user approval, flag it as a design change request.
- Preserve accessibility, responsive behavior, and interaction states in code.

### 2. Stack and Technology Selection
- **Default**: React + Vite + TypeScript + Tailwind CSS + `motion` (Framer Motion). Real runnable project, never a
  single static HTML file unless explicitly requested.
- **Alternatives** by project requirements, team expertise, and existing codebase:
  - Next.js: content/SEO-driven sites, full-stack apps, server rendering
  - SvelteKit: lightweight, minimal boilerplate
  - Vue 3: balanced, gentle learning curve
  - Plain HTML/CSS/JS: **only** when the user explicitly asks for it (email templates, embedded snippets)
- **CSS methodology**: BEM, CSS Modules, or Tailwind CSS — document the choice.
- **Build tools**: Vite (fast dev server), Create React App (legacy), Turbopack (experimental).
- **Package managers**: npm (standard), yarn (zero installs, cache), pnpm (disk space efficient).

### 3. State Management
- Local state: useState, useReducer (React), let/const (vanilla).
- Global state: Context API, Redux, Zustand, Jotai, Recoil.
- Choose based on app complexity: simple forms → local state; complex dashboards → centralized store.

### 4. Component Implementation
- Break UI into reusable, composable components.
- Each component should have: prop interface, state, effects, and cleanup.
- Document component API (props, events, slots) for future maintainability.
- Keep components focused on one responsibility — avoid "god components."

### 5. Styling in Code
- Use the same color roles, typography scales, and spacing from the design system.
- Implement interaction states (focus, hover, active, disabled, loading) in CSS/JS.
- Honor `prefers-reduced-motion` in code transitions.
- Use CSS custom properties (themes) for color roles if the design system defines them.

### 6. Accessibility in Code
- Semantic HTML: heading hierarchy, landmarks, form labels.
- ARIA attributes only when necessary (native HTML preferred).
- Keyboard focus management for modals, drawers, and dynamic content.
- Contrast ratios maintained via CSS variables or direct values.
- Text alternatives for images and icons.

### 7. Responsive Behavior in Code
- Mobile-first CSS with media queries or utility-first approach.
- Test at breakpoints: 360px, 768px, 1024px, 1440px+.
- Use `clamp()` for fluid typography, avoid fixed pixel widths for major layout.
- No horizontal scroll at any breakpoint.

### 8. Motion in Code
- Implement the full motion system from `DESIGN.md`: entrance stagger, scroll reveals, hover/press, view/modal/drawer
  transitions using `motion` (`AnimatePresence`, `whileInView`, `useReducedMotion`) or GSAP where specified.
- Use spring physics or custom cubic-bezier easing; never raw `linear`.
- Honor `prefers-reduced-motion` media query and `useReducedMotion`; keep all content visible without motion.
- Never make motion necessary for understanding or operation.

### 9. Error Handling and Edge Cases
- Try/catch for async operations.
- User-friendly error messages (not stack traces).
- Loading states for fetches.
- Form validation (both client-side and server-side considerations).
- Edge cases: empty states, very long inputs, special characters, network failures.

### 10. Testing Principles
- Unit tests for utility functions and components.
- Visual regression testing for critical UI.
- Accessibility automated testing (axe, wave).
- Manual testing: keyboard navigation, screen reader, zoom (200%), mobile resize.

## Technology Evaluation Checklist

Before selecting a stack, evaluate:

| Criterion | Questions to Ask |
|---|---|
| **Project requirements** | What problem does this solve? What are the must-have features? |
| **Team expertise** | What languages/frameworks does the team already know? What's the learning curve? |
| **Performance needs** | Are there strict performance requirements (frame rates, load times)? |
| **Scalability** | Will the product need to grow (users, data, features) over 2–5 years? |
| **Ecosystem** | Are there needed integrations (APIs, third-party services, design tools)? |
| **Hosting/deployment** | Does the stack integrate with the target hosting platform (Netlify, Vercel, traditional hosting)? |
| **Budget/licensing** | Are there costs for commercial licenses, premium tools, or hosting? |
| **Timeline** | Is there a tight deadline that favors rapid development over perfect architecture? |

**Output**: A one-paragraph justification for the chosen stack, referencing at least 2 criteria above.

## Implementation Handoff Checklist

After deciding to continue, confirm each item before coding starts:

- [ ] User has approved proceeding from the artifact decision point
- [ ] Design artifact is finalized and labeled with assumptions
- [ ] Stack/technology has been selected via the evaluation checklist
- [ ] Code writing principles are documented and agreed upon
- [ ] Accessibility, responsive, and motion criteria are codified
- [ ] Component inventory from design is mapped to implementation components
- [ ] Project structure and folder convention are defined
- [ ] State management strategy is chosen
- [ ] CSS architecture (methodology, variables, theming) is selected
- [ ] Testing strategy is outlined (minimum unit + visual check)
- [ ] Deployment target and pipeline are identified

## How to Use This in the Skill

1. After `DESIGN.md` is written for the selected direction, state the stack in one plain line:
   > "Building with React + Vite + TypeScript + Tailwind + Motion. Reply 'stop' or name another stack to override."

2. Proceed immediately with implementation unless told to stop:
   - Document a one-paragraph stack justification using the Technology Evaluation Checklist
   - Follow the Implementation Handoff Checklist
   - Generate code with the defined principles, full motion layer, and working interactive logic
   - Run the build and verify before reporting done

## Last Checked

- Code principle sources (December 2026): React team guidelines, Svelte docs, W3C accessibility, CSS-Tricks styling patterns, Vite build docs.