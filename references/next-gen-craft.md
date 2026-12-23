# Next-Generation Craft Guide

How to make an interface look like it was designed by a strong studio rather than assembled from default patterns.
These are concrete decisions, not vague adjectives. Apply them in `DESIGN.md` and in code.

## 1. Composition before decoration

- **One focal point per screen.** Decide what the eye lands on first, then remove everything that competes.
- **Asymmetric balance.** Use uneven column ratios (e.g. 7:5, 8:4, 5:7), offset alignments, and intentional empty
  space. Symmetry is allowed for forms and data tables, not as the default for every section.
- **Rhythm of densities.** Alternate a full-bleed visual, a contained editorial block, and a compact functional
  band. Never stack four sections of the same height and structure.
- **Negative space is structural.** 30–45% breathing room on editorial screens; tighter on dense product tools.
- **One bespoke motif per project.** Derive a visual signature from the actual subject — a typographic device, a
  shape from the product, a data visualization, a photographic treatment — and repeat it with discipline.

## 2. Typography with a point of view

- **Pair with contrast:** an expressive display face + a highly legible body face, or one family used with extreme
  weight/width contrast. Avoid the default Inter-everywhere unless the product is a dense tool.
- **Fluid scale:** `clamp()` for display sizes; a documented modular scale for body, caption, and label.
- **Optical detail:** tighter letter-spacing on large display text (-0.02em to -0.04em), slight positive tracking on
  small uppercase labels (0.06em–0.12em), `font-variant-numeric: tabular-nums` on data.
- **Line measure:** 45–75 characters for body copy; never full-width paragraphs.
- **Weight discipline:** 2–3 weights maximum; hierarchy from size and space before weight.

## 3. Color as a system, not a palette dump

- **Three roles:** one dominant surface, one high-contrast ink, one restrained accent used sparingly for action and
  state. Add one neutral border/divider tone. That is enough for most products.
- **Subject-derived accent:** pull the accent from the product, brand, material, or industry — not from a default
  "SaaS purple" palette.
- **Tonal layering:** 2–3 close shades of the same hue create depth without blur or glow.
- **Contrast first:** verify 4.5:1 body, 3:1 large text and UI boundaries before aesthetic tuning.
- **Semantic states:** define distinct success, warning, error, and info roles that do not rely on color alone.

## 4. Material, depth, and imagery

- **Depth through scale, border, and shadow restraint:** a 1px hairline and a subtle low-opacity shadow beat a heavy
  glow or blurred glass panel.
- **Imagery treatment:** crop intentionally, maintain consistent aspect ratios within a context, use real or
  well-sourced photography where the subject calls for it, and give every image a job.
- **Product truth:** show the actual interface, product, or workflow — never an abstract placeholder where the
  thing itself should be.
- **Icons:** a single consistent family, used only where they clarify meaning; never decorative icon soup.

## 5. Motion as choreography

- **Entrance:** one coordinated sequence for the first screen with staggered related elements (60–90ms stagger),
  not everything flying in at once.
- **Scroll:** reveal sections once on entry with a small translation; never fade-in on every element.
- **Interaction:** hover, press, and focus produce immediate physical feedback (150–220ms). Buttons step down on
  press; linked cards lift subtly; images scale inside their frame.
- **Transitions:** use `AnimatePresence` (or equivalent) for modals, drawers, tabs, and route changes so state
  changes feel continuous.
- **Signature moment:** one memorable, purposeful interaction per site tied to the product — a live preview, a
  tab switcher that morphs content, an interactive before/after, a coordinated data reveal.
- **Reduced motion:** all choreography collapses to instant or <50ms opacity-only; no content stays hidden.

## 6. Functional polish (what makes it feel real)

- Every control does something real; state changes are visible and reversible.
- Forms: inline validation, specific error messages, clear success feedback, sensible defaults.
- Data: loading skeletons, empty states with a next action, error states with retry.
- Navigation: active state, focus trap in overlays, Escape to dismiss, mobile menu that behaves properly.
- Micro-details: scroll progress where useful, keyboard shortcuts where appropriate, tabular numbers on figures,
  visible focus rings that match the design language.

## 7. Copy with a voice

- Write specific, concrete, plain sentences. Name the thing and its benefit.
- No hype words, no fabricated claims, no generic mission statements.
- Every assumption or stand-in value is labeled once, in plain words, not scattered as asterisks.

## 8. Studio-quality self-check

Before sign-off, ask:
1. Would this be embarrassing next to a real product in this industry?
2. Is there a clear focal point and a deliberate composition, or is it a grid of equal boxes?
3. Could the accent color be swapped with any random AI palette and nothing would break? If yes, derive it from the subject.
4. Does the motion add hierarchy and feedback, or is it decoration?
5. Does every button work and does every state exist?
