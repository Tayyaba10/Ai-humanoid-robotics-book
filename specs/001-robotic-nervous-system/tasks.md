---
description: "Task list for feature implementation"
---

# Tasks: Module 1: The Robotic Nervous System (ROS 2)

**Input**: Design documents from `/specs/001-robotic-nervous-system/`
**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: The examples below include test tasks. Tests are OPTIONAL - only include them if explicitly requested in the feature specification.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

- The paths below follow the project structure defined in `plans/book-architecture/plan.md`.

---

## Phase 1: Setup

**Purpose**: Create the basic directory structure for this module.

- [X] T001 Create directory for Module 1 content at `docs/module1/`
*   [X] T002 Create directory for Module 1 assets at `static/img/module1/`
*   [ ] T002.5 [P] Create ROS 2 package 'my_ros2_package' using 'ros2 pkg create --build-type ament_python my_ros2_package --dependencies rclpy std_msgs'

---

## Phase 2: Foundational

**Purpose**: Create the core chapter file and integrate it into the book's navigation.

- [X] T003 Create the main chapter file `docs/module1/ros2-fundamentals.mdx`
- [X] T004 Add "Module 1" to the Docusaurus sidebar configuration in `sidebar.js`

---

## Phase 3: User Story 1 - Student Project Kick-start (Priority: P1) 🎯 MVP

**Goal**: Deliver the core learning objective: a student can understand and use ROS 2's fundamental publisher/subscriber pattern.

**Independent Test**: The exercise code for the publisher/subscriber system can be run successfully, and messages are passed as expected.

### Implementation for User Story 1

- [X] T005 [US1] Write introduction to ROS 2 concepts (Nodes, Topics, Services, Actions) in `docs/module1/ros2-fundamentals.mdx`
- [X] T006 [US1] Create a simple publisher node Python script `src/ros2_examples/m1_publisher.py`
- [X] T007 [US1] Create a simple subscriber node Python script `src/ros2_examples/m1_subscriber.py`
- [X] T008 [US1] Add a step-by-step exercise for running the publisher/subscriber in `docs/module1/ros2-fundamentals.mdx`
- [X] T009 [P] [US1] Create a diagram illustrating the pub/sub architecture and save it to `static/img/module1/pub_sub_diagram.svg`
- [X] T010 [US1] Embed the pub/sub diagram into `docs/module1/ros2-fundamentals.mdx`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently. The core chapter content and code examples are in place.

---

## Phase 4: User Story 2 - Educator's Course Material (Priority: P2)

**Goal**: Enhance the content from US1 to be easily reusable for educators.

**Independent Test**: The diagrams and code examples are clear and well-documented enough to be dropped into a lecture or lab assignment.

### Implementation for User Story 2

- [X] T011 [US2] Add detailed comments to the example Python scripts in `src/ros2_examples/` to explain the code for educators.
- [X] T012 [P] [US2] Create a high-level ROS 2 architecture diagram and save it to `static/img/module1/ros2_architecture.svg`
- [X] T013 [US2] Embed the architecture diagram into `docs/module1/ros2-fundamentals.mdx`

**Checkpoint**: At this point, the chapter is suitable for use in an educational setting.

---

## Phase 5: User Story 3 - Hobbyist Robot Simulation (Priority: P3)

**Goal**: Add content explaining URDF for robot modeling, allowing a hobbyist to create and visualize a simple robot model.

**Independent Test**: A user can follow the guide to create a valid URDF file that loads in a visualization tool like Rviz without errors.

### Implementation for User Story 3

- [X] T014 [US3] Write content explaining the structure of a URDF file in `docs/module1/ros2-fundamentals.mdx`
- [X] T015 [US3] Create a sample URDF file for a simple humanoid robot `src/ros2_examples/simple_humanoid.urdf`
- [X] T016 [US3] Add a guide on how to visualize the URDF in Rviz in `docs/module1/ros2-fundamentals.mdx`
- [X] T017 [P] [US3] Create a diagram of the URDF's link/joint structure and save to `static/img/module1/urdf_structure.svg`
- [X] T018 [US3] Embed the URDF diagram into `docs/module1/ros2-fundamentals.mdx`

**Checkpoint**: All specified user stories are now implemented.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final review, adding troubleshooting, and ensuring all constraints are met.

- [X] T019 Add a "Troubleshooting" section for common environment setup issues in `docs/module1/ros2-fundamentals.mdx`
- [X] T020 Add citations to official ROS 2 documentation in `docs/module1/ros2-fundamentals.mdx`
- [X] T021 Review the entire chapter for clarity, grammar, and adherence to the 1500-2500 word count.
*   [X] T022 Run a local Docusaurus build (`npm run build`) to validate all content, links, and assets for Module 1.
*   [ ] T022.5 Verify ROS 2 package reproducibility by setting up/using a documented environment (e.g., Docker) and ensuring all examples run.

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately.
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories.
- **User Stories (Phase 3-5)**: All depend on Foundational phase completion.
- **Polish (Phase 6)**: Depends on all user stories being complete.

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2). No dependencies on other stories.
- **User Story 2 (P2)**: Can start after Foundational (Phase 2). Enhances artifacts from US1.
- **User Story 3 (P3)**: Can start after Foundational (Phase 2). Can be worked on in parallel with US1 and US2.

### Within Each User Story
- For this project, content tasks should generally precede diagramming and code examples, but parallel work is possible.
- Models before services -> Not applicable here.
- Services before endpoints -> Not applicable here.

### Parallel Opportunities

- Once Foundational phase completes, US1, US2, and US3 can largely be worked on in parallel.
- Diagram creation tasks (e.g., T009, T012, T017) can be done in parallel with content writing tasks.
- Python and URDF code creation can be done in parallel with the main MDX writing.

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently by running the code and reviewing the chapter content.

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready.
2. Add User Story 1 → Test independently → Chapter has its core value.
3. Add User Story 2 & 3 → Test independently → Chapter is enriched with more content.
4. Complete Polish phase -> Chapter is ready for final review.
