# Contributing to UniDesign

Thank you for wanting to improve UniDesign. This skill is built on strict quality standards — anti-slop, next-generation craft, and verified gates. All contributions must honor those standards.

## Ways to contribute

### 1. Fix anti-slop gaps
If you find a pattern that should be banned (or un-banned) in `references/anti-slop.md`, open an issue describing:
- The pattern
- Why it should be banned/un-banned
- The positive replacement (if adding)

### 2. Add craft techniques
`references/next-gen-craft.md` documents the quality bar. Contributions are welcome for:
- New composition strategies
- Typographic pairings that avoid AI defaults
- Motion choreography patterns
- Color system extensions
- Submit as a pull request with clear rationale

### 3. Expand the one-line autopilot
`references/one-line-expansion.md` defines the 1 → 100 contract. Contributions include:
- New direction-generation rules (still 3 directions, still anti-slop)
- Additional sections for `DESIGN.md`
- Improved auto-derivation logic
- Submit as a pull request

### 4. Improve the gate checker
`scripts/check_design_gates.py` validates DESIGN.md against gates G2–G9. Contributions improve:
- Keyword coverage
- Anti-slop pattern detection
- Section verification
- Submit as a pull request

### 5. New scripts or references
Add utility scripts, reference links, or template improvements in the appropriate `references/` or `templates/` folders, following the existing structure and quality bar.

## Development setup

```bash
# 1. Install the skill in your local environment
npx skills add https://github.com/Vsad-Laboratories/UniDesign --skill UniDesign

# 2. Install Python dependencies
pip install requests beautifulsoup4

# 3. Run the gate checker on a DESIGN.md to verify it passes
python scripts/check_design_gates.py DESIGN.md

# 4. Verify the build (React + Vite + TS + Tailwind + Motion)
npm run build  # or the framework equivalent

# 5. Verify anti-slop: no banned patterns appear in DESIGN.md or implementation
```

## Pull request process

1. **Fork the repo** and create a branch from `main`: `git checkout -b feature/brief-name`
2. **Make your changes** — follow the existing patterns, anti-slop rules, and quality bar.
3. **Run the gates** locally:
   ```bash
   python scripts/check_design_gates.py DESIGN.md
   ```
   Ensure PASS on all gates before committing.
4. **Commit with a clear message** — one line, descriptive.
5. **Push and open a pull request** against `Vsad-Laboratories/UniDesign/main`.

The maintainer will review your change against the quality bar. Changes that introduce AI slop, skip gates, or violate anti-slop rules will be declined with explanation.

## Code style and anti-slop

- **Never** add neons, cyberpunk glows, purple-blue gradients, grid backgrounds, glassmorphism by reflex, or fake social proof.
- **Always** use subject-derived accents, asymmetric composition, one focal point per screen, and expressive typography with real contrast.
- **Always** verify `DESIGN.md` passes all 12 sections and the gate checker before submitting.
- **Write plain, direct** — no questionnaires, no hidden requirements, no vague adjectives without values.

## Reporting issues

Use the GitHub issue tracker. Include:
- A clear title
- The UniDesign version (check `SKILL.md` line 3)
- Steps to reproduce (if bug)
- Expected vs. actual behavior
- Relevant `DESIGN.md` excerpt or gate check output

## License

By contributing, you agree that your contributions are licensed under the MIT license that covers this project.
