# Implementation Plan: Book Architecture & Deployment

**Branch**: `master` | **Date**: 2025-12-09 | **Spec**: (Meta-plan for entire book)
**Input**: User's detailed planning outline for Docusaurus & GitHub Pages

## Summary

This plan outlines the architecture, structure, and deployment strategy for the book project using Docusaurus (v2) and GitHub Pages. It details the setup for content integration (MDX, code, diagrams), defines the book's module-to-chapter mapping, and establishes research and quality validation approaches to ensure a reproducible and maintainable documentation site.

## Technical Context

**Language/Version**: JavaScript/Node.js (for Docusaurus, latest LTS recommended), Markdown/MDX.  
**Primary Dependencies**: Docusaurus (v2), npm/yarn, Git.  
**Storage**: GitHub repository (for all book content and Docusaurus project files).  
**Testing**: `npm run build` (local build validation), `npm run serve` (local preview), static link checking tools, visual rendering checks in browsers.  
**Target Platform**: Web browser (for readers), GitHub Pages (for hosting).  
**Project Type**: Static site generator (Docusaurus).  
**Performance Goals**: Fast page load times, responsive UI across devices.  
**Constraints**: Each chapter 1500-2500 words, MDX format, diagrams reproducible, successful GitHub Pages deployment, open-source tooling.  
**Scale/Scope**: Book consisting of 4 modules, each with multiple chapters and supporting assets.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

This plan fully aligns with the project's Constitution:
- **Spec-Driven Creation**: This plan defines the architecture for how all subsequent chapter specs will be integrated.
- **Technical Accuracy**: Relies on official Docusaurus and GitHub Pages documentation.
- **Reproducibility & Transparency**: Emphasizes using reproducible code snippets, workflows, and deployment processes.
- **Clarity for Developers & Students**: Aims for a clear, step-by-step Docusaurus setup.
- **Tool-Aligned Writing Philosophy**: Integrates Docusaurus (a standard documentation tool) into the workflow.
- **Book Structure**: Explicitly defines module-to-chapter mapping.
- **Documentation Quality**: Ensures MDX format and build validation.
- **Versioning & Deployment**: Directs towards GitHub Pages deployment with validation.
- **Tooling**: Specifies open-source Docusaurus and Git.

All constitutional gates are passed; this plan provides the architectural foundation to uphold the project's principles.

## Project Structure

### Documentation (this project)

```text
plans/book-architecture/
├── plan.md              # This file
├── research.md          # Phase 0 output: Research findings on Docusaurus, GitHub Pages, etc.
├── data-model.md        # Phase 1 output: Logical structure of the book (modules, chapters)
└── quickstart.md        # Phase 1 output: Docusaurus setup and basic usage guide

docs/                  # Docusaurus content root for all modules and chapters
├── module1/
│   ├── chapter1.mdx
│   └── ...
├── module2/
│   └── ...
└── ...

blog/                  # Optional: for book updates/news within Docusaurus
    └── ...

static/                # Static assets (images, diagrams, simulation screenshots, favicons)
    └── ...

src/                   # Docusaurus custom components/pages (if needed for advanced features)
    └── ...

docusaurus.config.js   # Main Docusaurus configuration file
sidebar.js             # Docusaurus sidebar configuration, mapping modules to chapters
```

**Structure Decision**: The proposed structure directly maps to Docusaurus's conventions, organizing content under `docs/` with subdirectories for modules. This promotes modularity and maintainability while leveraging Docusaurus's built-in routing and sidebar generation.

## Complexity Tracking

(No violations expected, thus no complexity tracking table needed.)

## Decisions needing documentation (from user prompt)

- **Docusaurus version choice**: Docusaurus v2 (latest stable recommended) for modern features and community support. Plugins/extensions will be explored during research phase as needed for specific functionalities (e.g., Mermaid diagrams).
- **GitHub Pages deployment strategy**: Deployment will utilize the `gh-pages` branch for the built static site. CI/CD automation via GitHub Actions will be implemented to automatically build and deploy on pushes to `master`.
- **Static assets**: All images, diagrams, and simulation screenshots will be stored in the `static/` directory and referenced with absolute paths in MDX content. Docusaurus handles efficient serving of these assets.
- **Navigation & search**: The `sidebar.js` file will define the sidebar structure, mapping modules to chapters. Docusaurus's built-in search will be used, with potential configuration for Algolia DocSearch if needed for advanced functionality (will be researched).
- **Theme and layout**: A minimalistic Docusaurus theme will be adopted initially for readability. Custom design elements will be considered if necessary to enhance the book's branding or specific UX requirements, without over-complicating.

## Testing Strategy (from user prompt)

- **Local build validation**: `npm run build` will be executed locally to ensure the site compiles without errors. `npm run serve` will be used for local preview and testing.
- **Content rendering**: All MDX pages will be checked to ensure they render correctly, including code blocks (with syntax highlighting), internal links, cross-module links, and sidebar navigation.
- **Diagram rendering**: Visual validation will confirm that diagrams (e.g., Mermaid, screenshots of Unity/Gazebo outputs) render as intended.
- **GitHub Pages deployment**: After deployment, the live site will be thoroughly checked to confirm it matches the local build and is fully functional.
- **Continuous integration**: An optional GitHub Actions workflow will be developed to automate the build and deploy process to GitHub Pages on relevant branch pushes.

## Research approach (from user prompt)

- **Research Docusaurus & GitHub Pages documentation**: Thoroughly review official documentation for best practices, configuration options, and deployment specifics.
- **Community examples**: Explore existing Docusaurus sites and GitHub Pages deployments for inspiration and solutions to common challenges.
- **Plugin references**: Investigate Docusaurus plugins for functionalities like advanced search, diagram rendering, or specific MDX enhancements.
- **Research-concurrent approach**: Deployment steps will be verified incrementally while chapters are being written to catch issues early.

## Phases (from user prompt)

1.  **Research**: Gather official Docusaurus & GitHub Pages documentation, community examples, and plugin references.
2.  **Foundation**: Create the GitHub repository structure and define the folder mapping for modules and chapters within Docusaurus.
3.  **Analysis**: Build the local Docusaurus site, integrate static assets, and thoroughly check MDX content and code examples for correct rendering and functionality.
4.  **Synthesis**: Configure the deployment to GitHub Pages, verify the live site, and develop or update the CI/CD workflow using GitHub Actions for automated deployment.
