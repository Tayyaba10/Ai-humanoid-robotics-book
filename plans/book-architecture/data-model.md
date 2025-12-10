# Data Model: Book Logical Structure

**Plan**: [plan.md](./plan.md) | **Date**: 2025-12-09

## Overview

This document defines the logical "data model" for the book's content, outlining the hierarchical structure of Modules, Chapters, and Sections. This model will guide the organization of files within the Docusaurus `docs/` directory and the configuration of the Docusaurus sidebar.

## Entities

### 1. Book

-   **Description**: The top-level container for all content.
-   **Attributes**:
    -   `title`: (String) The main title of the book.
    -   `author`: (String) The author(s) of the book.
    -   `version`: (String) Semantic version of the book (e.g., "1.0.0").
    -   `modules`: (List of Module) Collection of all modules in the book.
    -   `deployment_status`: (Enum: "Draft", "Published") Current publication status.

### 2. Module (Part)

-   **Description**: A major thematic division of the book, grouping related chapters. Analogous to "Parts" in traditional books.
-   **Attributes**:
    -   `id`: (String) Unique identifier (e.g., "module1").
    -   `title`: (String) Display title of the module (e.g., "The Robotic Nervous System (ROS 2)").
    -   `order`: (Integer) Display order within the book.
    -   `chapters`: (List of Chapter) Collection of chapters belonging to this module.
    -   `slug`: (String) URL-friendly identifier for Docusaurus routing (e.g., `/docs/module1`).
-   **Relationships**:
    -   One-to-many with Book (Book has many Modules).
    -   One-to-many with Chapter (Module has many Chapters).

### 3. Chapter

-   **Description**: A primary unit of content delivery within a module. Each chapter corresponds to a single MDX file.
-   **Attributes**:
    -   `id`: (String) Unique identifier (e.g., "chapter1").
    -   `title`: (String) Display title of the chapter.
    -   `order`: (Integer) Display order within its parent module.
    -   `sections`: (List of Section) Collection of sections within this chapter (derived from markdown headings).
    -   `word_count`: (Integer) Actual word count of the chapter content.
    -   `status`: (Enum: "Draft", "Review", "Complete") Current development status.
    -   `spec_link`: (String) Link to the corresponding feature specification (e.g., `specs/001-module-name/spec.md`).
    -   `slug`: (String) URL-friendly identifier for Docusaurus routing (e.g., `/docs/module1/chapter1`).
-   **Relationships**:
    -   Many-to-one with Module (Chapter belongs to one Module).
    -   One-to-many with Section (Chapter has many Sections).

### 4. Section

-   **Description**: A sub-division within a chapter, defined by markdown headings (H2, H3, etc.).
-   **Attributes**:
    -   `title`: (String) Title of the section.
    -   `level`: (Integer) Heading level (e.g., 2 for H2, 3 for H3).
-   **Relationships**:
    -   Many-to-one with Chapter (Section belongs to one Chapter).

### 5. Asset

-   **Description**: Any non-MDX file directly associated with chapter content (images, diagrams, code examples, simulation files).
-   **Attributes**:
    -   `name`: (String) Filename.
    -   `type`: (String) File type (e.g., "image/png", "code/python").
    -   `path`: (String) Relative path within the `static/` directory or chapter-specific sub-directories.
    -   `referenced_by`: (List of Chapter) List of chapters that reference this asset.
-   **Relationships**:
    -   Many-to-many with Chapter (Assets can be referenced by multiple Chapters).

## Example Structure (Docusaurus File Mapping)

```
docs/
├── module1/                                # Corresponds to Module 1
│   ├── _category_.json                     # Docusaurus category metadata (title, position)
│   ├── introduction.mdx                    # Chapter 1: Introduction to Module 1
│   ├── chapter1-nodes-topics.mdx           # Chapter 2: ROS 2 Nodes and Topics
│   └── chapter2-urdf-modeling.mdx          # Chapter 3: URDF Robot Modeling
├── module2/                                # Corresponds to Module 2
│   ├── _category_.json
│   ├── chapter1-gazebo-basics.mdx
│   └── chapter2-unity-viz.mdx
├── introduction.mdx                        # Overall book introduction
└── _category_.json                         # Main docs category metadata
```

## Validation Rules

-   Each `Module` MUST have a unique `id` and `order`.
-   Each `Chapter` MUST have a unique `id` and `order` within its parent `Module`.
-   `Chapter.word_count` MUST be within `1500-2500` (from Constitution).
-   Each `Chapter` MUST have a `spec_link` to a valid feature specification.
-   All `Asset` paths MUST be valid and accessible by Docusaurus.
-   Docusaurus sidebar configuration (`sidebar.js`) MUST accurately reflect the `Book` -> `Module` -> `Chapter` hierarchy.