# Industry Playbooks

Industry-specific guidance so designs fit the product's audience, regulations, and expectations. Apply the playbook matching the project's industry during Phase 4 (visual direction) and Phase 6 (gates).

## Fintech / banking / dashboard

**Audience:** Analysts, account holders, advisors. High expertise, task-focused, risk-averse.
**Visual direction:** Dense data, high contrast, monospace for numbers, tables, clear status badges, minimal decoration.
**Key patterns:** Sidebar navigation, data tables, status chips (pending/success/error), numeric data visualization, modal confirmations for destructive actions.
**Regulatory:** GDPR/CCPA data handling, financial disclosure text, secure session indicators, 2FA prompts.
**Gates:** Contrast critical (financial data readable), keyboard operability (power users), focus visible, error states specific.
**Avoid:** Oversized heroes, decorative animation, glassmorphism, trendy typography that reduces scanability.

## E-commerce / marketplace

**Audience:** Shoppers, sellers. Mixed expertise, conversion-focused, mobile-heavy.
**Visual direction:** Product-first, large clear product imagery, price prominence, "Add to Cart" CTA, trust signals (reviews, secure checkout).
**Key patterns:** Product grid, product detail page, cart drawer, checkout flow, filters/sorting, search bar, trust badges.
**Regulatory:** Price transparency, return policy, tax/shipping calculation, accessibility for product images (alt text).
**Gates:** Primary task (buy) unmistakable within 5 seconds, CTA prominent, mobile checkout flow, image alt text.
**Avoid:** Hero animations delaying product browse, excessive cards, trendy typography hiding prices.

## SaaS / B2B software

**Audience:** Team members, admins. Task-focused, repeated use, efficiency-valued.
**Visual direction:** Clean, scannable, consistent component system, clear navigation, status indicators, empty states with CTAs.
**Key patterns:** Top/sidebar nav, dashboard overview, data tables, forms with inline validation, settings pages, onboarding checklist.
**Regulatory:** SSO/login, data export, accessibility for forms, keyboard navigation.
**Gates:** Task clarity, keyboard operability, responsive dashboard, form validation, empty states.
**Avoid:** Marketing-style oversized heroes, decorative glass effects, motion required to operate.

## Healthcare / medical

**Audience:** Patients, providers, caregivers. Mixed expertise including elderly/disabled, high trust requirement.
**Visual direction:** Calm, legible, high contrast, large touch targets, clear typography, simple language.
**Key patterns:** Appointment scheduling, patient portal, medication lists, provider directories, symptom checkers.
**Regulatory:** HIPAA (US) / GDPR health data, WCAG AA strongly recommended, clear consent, emergency info prominent.
**Gates:** Contrast and touch targets critical, keyboard operability, plain language, error recovery, alt text for medical imagery.
**Avoid:** Decorative animation, low contrast, small touch targets, jargon, color-only status cues.

## Media / publishing / content

**Audience:** Readers, viewers. Consumption-focused, varied devices, scannable.
**Visual direction:** Typography-first, generous measure (45–90 chars/line), clear article structure, reading progress, related content.
**Key patterns:** Article page, hero feature, category grid, author bio, newsletter signup, video/audio players.
**Regulatory:** Accessibility for media (captions, transcripts, alt text), cookie consent.
**Gates:** Readability (line measure, contrast), responsive text scaling, keyboard media controls, alt text.
**Avoid:** Decorative animation interrupting reading, oversized heroes pushing content down, trendy fonts harming legibility.

## Nonprofit / community / civic

**Audience:** Donors, volunteers, citizens. Mission-driven, varied expertise, mobile-accessible.
**Visual direction:** Mission-first, clear value proposition, donation/volunteer CTAs, trust stories, simple navigation.
**Key patterns:** Donation form, volunteer sign-up, impact stats, event calendar, blog/news, contact.
**Regulatory:** Donation receipts, accessibility (public-facing), privacy policy.
**Gates:** Donation CTA prominent, form accessibility, responsive mobile donations, clear language.
**Avoid:** Complex navigation, decorative animation, hidden CTAs, invented impact metrics.

## Universal anti-slop rules (apply to every playbook)

Regardless of industry, run `references/anti-slop.md` before proposing directions and before sign-off: no neons,
no grids everywhere, no glass/glow/gradient clichés, no fake social proof, no hype copy, no animation spam.
Then apply `references/next-gen-craft.md` to give the project one focal point, a subject-derived accent, expressive
typography, four-layer motion choreography, and one bespoke motif.

## How to apply a playbook

1. Identify the industry from the brief (Brief Architect role).
2. Read the matching playbook section and the universal anti-slop rules.
3. Apply its visual direction, key patterns, and gate notes during direction generation (Art Director) and gate review (Critic).
4. Document which playbook guidance was followed and any deliberate departures with rationale in `DESIGN.md`.
