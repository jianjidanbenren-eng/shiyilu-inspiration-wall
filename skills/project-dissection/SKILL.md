---
name: project-dissection
description: Dissect websites, UI designs, open-source repositories, and Vibe Coding projects into actionable, reusable design and engineering patterns across four layers (Skeleton, Surface, Tactile Feel, and Mechanism). Use whenever the user shares a website URL, screenshot, GitHub repository, or design reference and asks to dissect, analyze, break down, learn from, or extract reusable takeaways or DESIGN.md rules from it (including Chinese triggers like 拆解项目, 拆解网站, 拆解页面, 分析设计, 看这个网站好在哪).
---
# Project Dissection

Break down any high-craft website, UI design, or open-source repository into concrete, reusable design tokens, interaction vocabulary, anti-patterns, and engineering mechanisms instead of vague aesthetic praise.

## When to Use

- The user shares a website URL, screenshot, or GitHub repository and asks how to dissect, study, or learn from it.
- The user wants to understand why a page feels refined or "non-AI-slop" and translate that judgment into prompts or DESIGN.md rules.
- The user wants structured reusable takeaways to save into a personal inspiration library or apply to a current build.

## Steps

1. Inspect the real source first before commenting. When a URL or repository is given, read its live structure, copy, layout, or core files so every observation is grounded in what actually exists.

2. Dissect across four progressive layers, turning visual impressions into measurable parameters or transferable rules:

   - **Layer 1 - Skeleton (Layout, Grid, and Visual Flow)**: Identify container max-width, column/grid structure, whitespace ratio, typographic scale hierarchy, and primary focal point. Check whether the page still reads clearly in grayscale or squinted view without relying on color.
   - **Layer 2 - Surface (Materiality, Boundaries, and Restraint)**: Analyze the boundary trio (border hairlines vs. subtle elevation vs. 3%-5% tonal surface shifts), nested corner radii, accent color budget (strong designs typically keep high-saturation accents under 10%), and cohesion across icons, fonts, and imagery.
   - **Layer 3 - Tactile Feel (Micro-interactions and Subtraction)**: Examine key states (hover, press, expand, filter switch, empty/loading states), timing and easing restraint, and explicitly list what the author intentionally removed (clutter, redundant badges, heavy chrome, generic AI-slop cards).
   - **Layer 4 - Mechanism (Highest-Leverage 10% of Implementation)**: For codebases or web apps, skip line-by-line reading and pinpoint the exact design-token file, CSS/shader trick, state model, or workflow script that delivers the signature effect.

3. Distill into three compact, reusable outputs at the end of the dissection:

   - **Interaction / Aesthetic Vocabulary**: 2 to 4 precise terms naming the signature techniques (so the user can invoke them accurately in future AI prompts).
   - **Anti-Pattern Avoided**: 1 to 2 specific cheap or generic defaults this project deliberately avoids.
   - **Direct Next-Build Takeaway**: 1 to 2 concrete rules or code patterns the user can copy directly into their own DESIGN.md, stylesheet, or component library.

## Gotchas

- Avoid empty adjectives ("clean", "modern", "premium", "sleek") without tying each claim to a concrete spacing ratio, border treatment, color proportion, or interaction detail.
- Do not summarize the whole repository or list every feature; focus strictly on the 10% that makes the design or engineering worth stealing.
- Match the user's language and keep each layer crisp so the output can be saved directly as a reference card.
