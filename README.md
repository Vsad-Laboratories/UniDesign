# UniDesign

**A reusable AI-agent skill for designing, evaluating, planning, and implementing user interfaces.**

UniDesign helps agents create interfaces that fit the product, audience, content, and constraints—not force every project into the same visual style. It provides structured workflows, design-quality gates, industry guidance, reusable assets, implementation principles, and curated references.

> **Core principle:** Understand the product and its users before choosing a visual direction. Clearly distinguish concepts, wireframes, specifications, and implementation. Label assumptions and placeholders.

## What UniDesign helps with

- Designing new websites and user interfaces across industries.
- Critiquing and improving existing designs.
- Planning information architecture and user flows.
- Creating visual directions, design specs, and implementation handoffs.
- Generating design tokens, SVG icons, color palettes, font pairings, and working examples.
- Applying accessibility, responsive-design, interaction, and content checks throughout the workflow.

## How the workflow works

UniDesign adapts its process to the task: small tasks can skip phases that are not relevant; larger or higher-consequence projects follow a more complete cycle.

```mermaid
flowchart TD
    A[Understand the brief and constraints] --> B{Brief ready?}
    B -- No --> C[Clarify or record assumptions]
    C --> A
    B -- Yes --> D[Define audience, tasks, and success criteria]
    D --> E[Plan information architecture and content]
    E --> F[Create three distinct visual directions]
    F --> G[Specify layout, type, color, imagery, and components]
    G --> H[Check accessibility, responsiveness, interaction, and content]
    H --> I{Quality gates pass?}
    I -- No --> J[Revise and re-check<br/>up to three cycles]
    J --> H
    I -- Yes --> K[Present variants for user selection]
    K --> L{User's next step}
    L -- Refine --> F
    L -- Assets only --> M[Generate design assets]
    L -- Implement --> N[Confirm implementation approach]
    N --> M
    M --> O[Provide handoff or working example]
    O --> P{Tools available?}
    P -- Yes --> Q[Run relevant checks or local preview]
    P -- No --> R[Document limitations and next steps]
