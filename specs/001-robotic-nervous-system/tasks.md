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

## Phase 1: Setup

**Purpose**: Create the basic directory structure for this module.

- [X] T001 Create directory for Module 1 content at `docs/module1/`
- [X] T002 Create directory for Module 1 assets at `static/img/module1/`
- [X] T003 Create directory for ROS 2 examples at `src/ros2_examples/`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create the main chapter file `docs/module1/ros2-fundamentals.mdx`
- [X] T005 Add "Module 1" to the Docusaurus sidebar configuration in `sidebar.js`
- [X] T006 Ensure `docs/intro.md` exists and is linked in sidebar
- [X] T007 Ensure `blog/welcome.md` exists and is correctly linked.
- [X] T008 Specify exact Python 3.10 version in `plans/001-robotic-nervous-system/plan.md`
- [X] T009 Specify exact Ubuntu 22.04 LTS version in `plans/001-robotic-nervous-system/plan.md`

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Student Project Kick-start (Priority: P1) 🎯 MVP

**Goal**: Deliver the core learning objective: a student can understand and use ROS 2's fundamental publisher/subscriber pattern.

**Independent Test**: The exercise code for the publisher/subscriber system can be run successfully, and messages are passed as expected.

### Implementation for User Story 1

- [X] T010 [US1] Write introduction to ROS 2 concepts (Nodes, Topics, Services, Actions) in `docs/module1/ros2-fundamentals.mdx`
- [X] T011 [P] [US1] Create a simple publisher node Python script `src/ros2_examples/m1_publisher.py`
- [X] T012 [P] [US1] Create a simple subscriber node Python script `src/ros2_examples/m1_subscriber.py`
- [X] T013 [US1] Add a step-by-step exercise for running the publisher/subscriber in `docs/module1/ros2-fundamentals.mdx`
- [X] T014 [P] [US1] Create a diagram illustrating the pub/sub architecture and save it to `static/img/module1/pub_sub_diagram.svg`
- [X] T015 [US1] Embed the pub/sub diagram into `docs/module1/ros2-fundamentals.mdx`
- [ ] T016 [P] [US1] Create ROS 2 package 'my_ros2_package' using 'ros2 pkg create --build-type ament_python my_ros2_package --dependencies rclpy std_msgs' in `~/ros2_ws/src/` (FAILED - ROS 2 environment not sourced)
- [ ] T017 [US1] Adapt `m1_publisher.py` and `m1_subscriber.py` to `my_ros2_package/my_ros2_package/`
- [ ] T018 [US1] Update `~/ros2_ws/src/my_ros2_package/setup.py` to include console_scripts entry points for publisher and subscriber.
- [ ] T019 [US1] Add instructions for building and running the ROS 2 package to `docs/module1/ros2-fundamentals.mdx`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently. The core chapter content and code examples are in place.

---

## Phase 4: User Story 2 - Educator's Course Material (Priority: P2)

**Goal**: Enhance the content from US1 to be easily reusable for educators.

**Independent Test**: The diagrams and code examples are clear and well-documented enough to be dropped into a lecture or lab assignment.

### Implementation for User Story 2

- [ ] T020 [US2] Add detailed comments to the example Python scripts in `src/ros2_examples/` (i.e., `m1_publisher.py`, `m1_subscriber.py`) to explain the code for educators.
- [ ] T021 [P] [US2] Create a high-level ROS 2 architecture diagram and save it to `static/img/module1/ros2_architecture.svg`
- [ ] T022 [US2] Embed the architecture diagram into `docs/module1/ros2-fundamentals.mdx`

**Checkpoint**: At this point, the chapter is suitable for use in an educational setting.

---

## Phase 5: User Story 3 - Hobbyist Robot Simulation (Priority: P3)

**Goal**: Add content explaining URDF for robot modeling, allowing a hobbyist to create and visualize a simple robot model.

**Independent Test**: A user can follow the guide to create a valid URDF file that loads in a visualization tool like Rviz without errors.

### Implementation for User Story 3

- [ ] T023 [US3] Write content explaining the structure of a URDF file in `docs/module1/ros2-fundamentals.mdx`
- [ ] T024 [P] [US3] Create a sample URDF file for a simple humanoid robot `src/ros2_examples/simple_humanoid.urdf`
- [ ] T025 [US3] Add a guide on how to visualize the URDF in Rviz in `docs/module1/ros2-fundamentals.mdx`
- [ ] T026 [P] [US3] Create a diagram of the URDF's link/joint structure and save to `static/img/module1/urdf_structure.svg`
- [ ] T027 [US3] Embed the URDF diagram into `docs/module1/ros2-fundamentals.mdx`

**Checkpoint**: All specified user stories are now implemented.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Final review, adding troubleshooting, and ensuring all constraints are met.

- [ ] T028 Add a "Troubleshooting" section for common environment setup issues in `docs/module1/ros2-fundamentals.mdx`
- [ ] T029 Add citations to official ROS 2 documentation in `docs/module1/ros2-fundamentals.mdx`
- [ ] T030 Review the entire chapter for clarity, grammar, and adherence to the 1500-2500 word count.
- [ ] T031 Run a local Docusaurus build (`npm run build`) to validate all content, links, and assets for Module 1.
- [ ] T032 Verify ROS 2 package reproducibility by setting up/using a documented environment (e.g., Docker) and ensuring all examples run.
- [ ] T033 Conduct a formal technical review of the chapter content for accuracy and adherence to specified constraints
- [ ] T034 Explicitly document the specific ROS 2 distribution and library versions in `docs/module1/ros2-fundamentals.mdx`

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately.
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories.
- **User Stories (Phase 3-5)**: All depend on Foundational phase completion.
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete.

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories.
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - Enhances artifacts from US1.
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - Can be worked on in parallel with US1 and US2.

### Within Each User Story
- For this project, content tasks should generally precede diagramming and code examples, but parallel work is possible.
- Tests (if included) MUST be written and FAIL before implementation
- Models before services
- Services before endpoints
- Core implementation before integration
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- All tests for a user story marked [P] can run in parallel
- Models within a story marked [P] can run in parallel
- Different user stories can be worked on in parallel by different team members

---

## Parallel Example: User Story 1

```bash
# Launch all tests for User Story 1 together (if tests requested):
# Example:
# Task: "[P] [US1] Unit test for publisher node in tests/unit/test_m1_publisher.py"
# Task: "[P] [US1] Unit test for subscriber node in tests/unit/test_m1_subscriber.py"

# Launch all models for User Story 1 together:
# Task: "[P] [US1] Create [Entity1] model in src/models/[entity1].py"
# Task: "[P] [US1] Create [Entity2] model in src/models/[entity2].py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

### Parallel Team Strategy

With multiple developers:

1. Team completes Setup + Foundational together
2. Once Foundational is done:
   - Developer A: User Story 1
   - Developer B: User Story 2
   - Developer C: User Story 3
3. Stories complete and integrate independently

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Verify tests fail before implementing
- Commit after each task or logical group
- Stop at any checkpoint to validate story independently
- Avoid: vague tasks, same file conflicts, cross-story dependencies that break independence