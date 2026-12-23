# Interaction and Motion

Guidance for interaction states, choreographed motion, and reduced-motion behavior. Motion is a **required** part of
the quality bar in UniDesign v4 — a static page with no choreography does not pass.

## Motion stack (default)

- `motion` (Framer Motion) for entrances, scroll reveals, `AnimatePresence` view swaps, spring hover/press, and
  `useReducedMotion`
- GSAP + ScrollTrigger for pinned or scroll-linked sequences when the design calls for it
- Lenis for smooth scrolling only when it serves the design and respects reduced motion

## Choreography requirements

Every implemented page includes all four layers:

| Layer | Requirement | Default |
|---|---|---|
| Entrance | First screen animates in once on load with stagger | `opacity 0→1`, `y 24→0`, 0.5–0.7s, `cubic-bezier(0.22, 1, 0.36, 1)` or spring `stiffness 260, damping 26` |
| Scroll | Sections/cards reveal on entry, not on every scroll tick | `whileInView`, `viewport={{ once: true, amount: 0.2 }}` |
| Interaction | Hover, press, focus, and state changes respond physically | 150–220ms, lift/scale 1.02, active press 0.98, spring feedback |
| Transition | Views, modals, drawers, tabs, and route changes animate | `AnimatePresence mode="wait"`, 200–320ms |

## Interaction states

Define all meaningful states for interactive elements. Document each state with visual and behavioral specs.

| State | Description | Visual specs |
|---|---|---|
| Focus | Keyboard or programmatic focus. | Visible focus indicator (3:1 contrast minimum). Do not remove focus outline without providing equivalent. |
| Hover | Pointer hovering over element (non-clicking). | Background/color change, underline, or other visual cue. |
| Active | Element being clicked/activated (pressed, tapped). | Down-state visual feedback; slight displacement or press effect. |
| Disabled | Element cannot be interacted with. | Reduced opacity (not lower than 0.5 contrast), cursor: not-allowed, no hover/active states. |
| Loading | Element or operation in progress. | Spinner or progress indicator + disabled state. Text description of progress when possible. |
| Visited/unchecked | Toggle state change (e.g., radio buttons, checkboxes). | Distinct visual state for on/off or visited/unvisited. |
| Error | Input validation or system error. | Inline text message + visual indication on the field (border color + error text). |

## Motion policy

Motion must be present, purposeful, and never required to understand or operate the interface.

### When to use motion

- **Establish hierarchy:** an entrance sequence guides the eye through the first screen.
- **Guide attention:** directional motion leads the eye to a new or changed element.
- **Confirm action:** brief physical feedback confirms the user's action (press, toast, state swap).
- **Illustrate relationship:** motion shows cause-and-effect between interacting elements (reordering, modal entrance, view transitions).

### When to avoid motion

- Motion that persists without user interaction and cannot be paused (auto-scrolling, infinite marquees).
- Flashing or blinking content that could trigger seizures (avoid completely; keep outside 3–55 Hz range).
- Motion that cannot be interrupted or dismissed.

### Reduced-motion preference

- Honor `prefers-reduced-motion` media query.
- For users who prefer reduced motion:
  - Replace animated transitions with instant or very fast (<50ms) transitions.
  - Reduce or eliminate non-essential animation (parallax, hover animations, skeleton screens with long fade-ins).
  - Preserve essential feedback: focus indicators, loading spinners, error messages still function; only the animation style changes.
- Do not rely on `prefers-reduced-motion` alone; test manually with the preference on and off.

### Duration and easing

- Entrance/exit 400–700ms, scroll reveals 400–600ms, hover/press 150–220ms, view swaps 200–320ms.
- Use spring physics or ease-out cubic-bezier curves that start quickly and settle smoothly.
- Never use `linear` for UI motion; easing conveys natural physical feel.

### Motion checklist

- [ ] Motion has a purpose (attention, confirmation, relationship, or decoration).
- [ ] `prefers-reduced-motion` is honored with a static alternative.
- [ ] No content is obscured or lost during motion.
- [ ] Motion can be interrupted or dismissed by user action.
- [ ] No flashing content in the 3–55 Hz range.
- [ ] Motion duration is appropriate to the context (not too fast to be missed, not too slow to frustrate).