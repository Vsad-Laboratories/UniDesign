# Anti-Slop Reference

The concrete list of patterns that make a design look AI-generated, generic, or cheap. Every item here is a **hard
ban** unless the user explicitly requests it and it serves a real purpose documented in `DESIGN.md`.

Read this before choosing a visual direction, before writing `DESIGN.md`, and again before sign-off.

## 1. Banned color and lighting tropes

- **No neons.** No neon purple, cyan, magenta, acid green, electric blue glows, or glowing borders.
- **No cyberpunk / dark-glow aesthetic** by default: no near-black `#000`/`#0a0a0a` canvas with luminous accents.
- **No purple-blue gradients.** No violet-to-indigo, no "AI startup" gradient buttons, no mesh gradients, no gradient
  text on headings, no rainbow text.
- **No colored drop-shadow glows** around cards, buttons, or icons (`box-shadow: 0 0 30px rgba(...)`).
- **No exaggerated color saturation** used to fake energy. One restrained accent beats five loud ones.

## 2. Banned layout and surface tropes

- **No grids everywhere.** Specifically banned:
  - Dotted / graph-paper / blueprint / wireframe grid backgrounds.
  - Card-grid-everything: repeating 3-column feature cards down every section.
  - Identical section rhythm (alternating centered heading + 3 cards, repeated 4 times).
  - Uniform equal-width boxes for content that has unequal importance.
- **No glassmorphism by default** (`backdrop-filter: blur`, frosted translucent panels floating over gradients).
- **No floating orbs, blobs, particles, rings, or animated background meshes.**
- **No oversized centered hero** with pill badge + huge gradient headline + two buttons + 3 stat cards + fake logo strip.
- **No decorative divider stripes, dashed containers, or "badge" spam** on every heading.
- **No symmetric centering of every element**; not everything belongs in a centered 600px column.

## 3. Banned content and icon tropes

- **No invented social proof:** fake logos, fake testimonials, fake customer counts, fake metrics, fake awards.
- **No lorem ipsum or "Your content here"** in a finished deliverable.
- **No slop vocabulary:** "revolutionary", "next-gen", "seamless", "elevate", "unlock", "supercharge",
  "game-changing", "empower", "cutting-edge", "effortlessly", "all-in-one platform" without concrete substance.
- **No emoji as UI icons**, no random icon libraries applied uniformly to every line of text.
- **No stock-photo clichés:** hands pointing at laptops, generic diverse team smiling at a whiteboard, abstract 3D
  pastel shapes standing in for real product value.
- **No placeholder domains or fake addresses** presented as real.

## 4. Banned motion tropes

- **No motion on every element.** No fade-up on every section, no parallax on text, no scroll-jacking.
- **No spinning, pulsing, or bouncing decorative loops** without user control.
- **No gratuitous spring wobble** on functional enterprise or clinical interfaces.
- **No entrance animation that hides content if JS fails**; content must be visible by default.

## 5. The positive replacement (what to do instead)

| Instead of | Do this |
|---|---|
| Neon accent on dark | One grounded, subject-derived accent on a considered light or deep-neutral surface |
| Grid background | Editorial whitespace, a single hairline rule, or a real compositional structure |
| 3 identical cards | One hero module + varied modules sized by actual importance |
| Glass panels | Solid surfaces with crisp borders, tonal layers, and deliberate elevation |
| Gradient headline | Typography with character: strong face pairing, tight tracking, generous scale contrast |
| Fake logos / stats | Real product detail, concrete capability, honest labeled assumption |
| Animation everywhere | One signature choreography + purposeful interaction feedback |
| Centered template | Asymmetric editorial composition with a clear focal point |

## 6. Pre-sign-off anti-slop scan

Scan `DESIGN.md` and the implementation for all of the above. For every hit:
1. Remove it or replace it with the positive alternative.
2. Record the replacement in one line in the report.
3. Never waive a slop rule to "make it look cooler" — restraint is the craft.
