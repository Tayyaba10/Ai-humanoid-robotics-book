---
id: 001
title: Establish Project Constitution for AI Book
stage: constitution
date: 2025-12-08
surface: agent
model: gemini
feature: none
branch: master
user: {{USER}}
command: /sp.constitution
labels: ["constitution", "project-setup"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  - none
---

## Prompt

/sp.constitution Project: AI/Spec-Driven Book Creation — Author a complete technical book using Docusaurus, Spec-Kit Plus, and Claude Code, and deploy to GitHub Pages.

Core Principles

Spec-Driven Creation

All chapters, modules, and content must originate from specifications generated via Spec-Kit Plus workflows.

Content refinement happens only after specs are approved.

Technical Accuracy

All technical explanations must be verified through official documentation (Docusaurus, GitHub Pages, AI tools, etc.).

AI-assisted content must be cross-checked before inclusion.

Reproducibility & Transparency

Every step of book creation (setup, writing, deployment) must be reproducible by readers.

Provide code snippets, workflows, and commands that can be executed exactly.

Clarity for Developers & Students

Audience: beginner–intermediate developers learning AI-assisted writing, documentation, and deployment.

Writing style: clear, practical, step-by-step.

Tool-Aligned Writing Philosophy

Use Claude Code and Spec-Kit Plus to ensure structured, spec-driven, and iterative improvements.

Maintain modularity: each chapter = one well-defined deliverable.

Key Standards

Book Structure:

Organized into modules (Parts), chapters, and sub-topics.

Each chapter starts with specs and ends with outcomes.

Documentation Quality:

Code examples must be lint-clean and runnable.

Use Docusaurus MDX format.

Source Requirements:

Use official documentation, reputable tutorials, and AI tool documentation.

For general AI knowledge: cite at least 20% authoritative sources.

Writing Standards:

Readability at Flesch-Kincaid grade 8–12.

All diagrams reproducible (Mermaid or Docusaurus-compatible images).

Zero plagiarism.

Versioning & Deployment:

GitHub repository must include version-controlled book

Deployments via GitHub Pages must be validated and tested.

Constraints

Book Length: 10–15 chapters

Total Word Count: ~15,000–25,000 words

Format: Docusaurus markdown (MDX)

Deployment: Must build and deploy on GitHub Pages successfully

Tooling:

Must be buildable entirely with open-source stack + given AI tools

Must not require proprietary paid tools for the reader

Success Criteria

Book Completeness

All planned chapters written following specs

All code demos tested and runnable

All diagrams generated and validated

Technical Quality

No broken links, commands, or code

No deployment errors in GitHub Pages

Full navigation and search working in the site

Spec-Driven Integrity

Every chapter tied to a corresponding /sp.specify

No content added outside the spec cycle

At least 2 iterations of refinement per chapter

Reader Outcomes

Reader can reproduce the complete project (local setup → writing → build → deploy)

Reader gains understanding of AI-assisted documentation

Feedback from 2–3 reviewers incorporated

## Response snapshot

The project constitution has been updated to version 1.0.0, reflecting a new set of principles for an AI-driven book creation project. This major update establishes guidelines for spec-driven content, technical accuracy, and reproducibility. Key standards, constraints, and success criteria have also been documented. All related templates have been checked for consistency.

## Outcome

- ✅ Impact: {{OUTCOME_IMPACT}}
- 🧪 Tests: {{TESTS_SUMMARY}}
- 📁 Files: {{FILES_SUMMARY}}
- 🔁 Next prompts: {{NEXT_PROMPTS}}
- 🧠 Reflection: {{REFLECTION_NOTE}}

## Evaluation notes (flywheel)

- Failure modes observed: {{FAILURE_MODES}}
- Graders run and results (PASS/FAIL): {{GRADER_RESULTS}}
- Prompt variant (if applicable): {{PROMPT_VARIANT_ID}}
- Next experiment (smallest change to try): {{NEXT_EXPERIMENT}}
