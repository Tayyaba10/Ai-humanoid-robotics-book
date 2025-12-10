<!--
Sync Impact Report:
- Version change: 0.0.0 -> 1.0.0
- Modified principles:
  - [PRINCIPLE_1_NAME] -> Spec-Driven Creation
  - [PRINCIPLE_2_NAME] -> Technical Accuracy
  - [PRINCIPLE_3_NAME] -> Reproducibility & Transparency
  - [PRINCIPLE_4_NAME] -> Clarity for Developers & Students
  - [PRINCIPLE_5_NAME] -> Tool-Aligned Writing Philosophy
- Added sections:
  - Key Standards & Constraints
  - Success Criteria
- Removed sections:
  - [PRINCIPLE_6_NAME]
- Templates requiring updates:
  - ✅ .specify/templates/plan-template.md
  - ✅ .specify/templates/spec-template.md
  - ✅ .specify/templates/tasks-template.md
- Follow-up TODOs: None
-->
# AI/Spec-Driven Book Creation Constitution

## Core Principles

### Spec-Driven Creation
All chapters, modules, and content must originate from specifications generated via Spec-Kit Plus workflows. Content refinement happens only after specs are approved.

### Technical Accuracy
All technical explanations must be verified through official documentation (Docusaurus, GitHub Pages, AI tools, etc.). AI-assisted content must be cross-checked before inclusion.

### Reproducibility & Transparency
Every step of book creation (setup, writing, deployment) must be reproducible by readers. Provide code snippets, workflows, and commands that can be executed exactly.

### Clarity for Developers & Students
Audience: beginner–intermediate developers learning AI-assisted writing, documentation, and deployment. Writing style: clear, practical, step-by-step.

### Tool-Aligned Writing Philosophy
Use Claude Code and Spec-Kit Plus to ensure structured, spec-driven, and iterative improvements. Maintain modularity: each chapter = one well-defined deliverable.

## Key Standards & Constraints

### Book Structure:
- Organized into modules (Parts), chapters, and sub-topics.
- Each chapter starts with specs and ends with outcomes.

### Documentation Quality:
- Code examples must be lint-clean and runnable.
- Use Docusaurus MDX format.

### Source Requirements:
- Use official documentation, reputable tutorials, and AI tool documentation.
- For general AI knowledge: cite at least 20% authoritative sources.

### Writing Standards:
- Readability at Flesch-Kincaid grade 8–12.
- All diagrams reproducible (Mermaid or Docusaurus-compatible images).
- Zero plagiarism.

### Versioning & Deployment:
- GitHub repository must include version-controlled book
- Deployments via GitHub Pages must be validated and tested.

### Constraints
- Book Length: 10–15 chapters
- Total Word Count: ~15,000–25,000 words
- Format: Docusaurus markdown (MDX)
- Deployment: Must build and deploy on GitHub Pages successfully
- Tooling:
  - Must be buildable entirely with open-source stack + given AI tools
  - Must not require proprietary paid tools for the reader

## Success Criteria

### Book Completeness
- All planned chapters written following specs
- All code demos tested and runnable
- All diagrams generated and validated

### Technical Quality
- No broken links, commands, or code
- No deployment errors in GitHub Pages
- Full navigation and search working in the site

### Spec-Driven Integrity
- Every chapter tied to a corresponding /sp.specify
- No content added outside the spec cycle
- At least 2 iterations of refinement per chapter

### Reader Outcomes
- Reader can reproduce the complete project (local setup -> writing -> build -> deploy)
- Reader gains understanding of AI-assisted documentation
- Feedback from 2–3 reviewers incorporated

## Governance
This Constitution is the single source of truth for project principles and standards. All work must comply with it. Amendments require a documented proposal, review, and an approved migration plan for dependent artifacts.

**Version**: 1.0.0 | **Ratified**: 2025-12-08 | **Last Amended**: 2025-12-08