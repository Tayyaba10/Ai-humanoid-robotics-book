---

description: "Task list for feature implementation"
---

# Tasks: Module 4: Vision-Language-Action (VLA) Capstone

**Input**: Design documents from `/specs/004-vla-capstone/`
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

- [X] T001 Create directory for Module 4 content at `docs/module4/`
- [X] T002 Create directory for Module 4 assets at `static/img/module4/`
- [X] T003 Create base `vla_assets/` directory at repository root (if needed for e.g. trained models)

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 Create the main chapter file `docs/module4/vla-capstone.mdx`
- [X] T005 Add "Module 4" to the Docusaurus sidebar configuration in `sidebar.js`
- [X] T006 Ensure Docusaurus `docs/intro.md` is correctly linked in sidebar.
- [X] T007 Ensure Docusaurus `blog/welcome.md` is correctly linked.

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Voice-Activated Commands (Priority: P1) 🎯 MVP

**Goal**: Deliver the foundational voice-to-text integration for robot commands.

**Independent Test**: The user can run a ROS 2 node that listens to a microphone. When the user speaks a phrase, the transcribed text is published to a ROS 2 topic and can be viewed with `ros2 topic echo`.

### Implementation for User Story 1

- [X] T008 [US1] Write content explaining OpenAI Whisper integration with ROS 2 in `docs/module4/vla-capstone.mdx`
- [X] T009 [P] [US1] Create ROS 2 Python node `src/ros2_examples/whisper_node.py` for audio capture and Whisper API integration.
- [X] T010 [US1] Ensure `whisper_node.py` accesses OpenAI API key from environment variables.
- [X] T011 [US1] Provide step-by-step exercise for setting up and running `whisper_node.py` in `docs/module4/vla-capstone.mdx`
- [X] T012 [US1] Add section on handling `Whisper API Failure` (retry logic) to `docs/module4/vla-capstone.mdx`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently. The core chapter content and code examples are in place.

---

## Phase 4: User Story 2 - Cognitive Planning and Action (Priority: P2)

**Goal**: Translate natural language commands into structured robot actions.

**Independent Test**: The user can publish a text command to the `/voice_transcript` topic and observe the planner node publishing a corresponding sequence of action goals (e.g., a navigation goal, then a manipulation goal) to the relevant action servers.

### Implementation for User Story 2

- [X] T013 [US2] Write content guiding creation of a Cognitive Planner module in `docs/module4/vla-capstone.mdx`
- [X] T014 [P] [US2] Create ROS 2 Python node `src/ros2_examples/planner_node.py` to subscribe to `/voice_transcript` and parse commands.
- [X] T015 [US2] Implement intent recognition and entity extraction logic within `planner_node.py`.
- [X] T016 [US2] Implement conversion of parsed commands to structured JSON/YAML action plans within `planner_node.py`.
- [X] T017 [US2] Integrate `planner_node.py` with ROS 2 action servers (mocked or from previous modules) to dispatch action goals.
- [X] T018 [US2] Add section on handling `Speech Recognition Errors` (confidence threshold, clarification) to `docs/module4/vla-capstone.mdx`
- [X] T019 [US2] Add section on handling `Task Execution Failure` (action feedback) to `docs/module4/vla-capstone.mdx`

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - Full Capstone Demonstration (Priority: P3)

**Goal**: Demonstrate an autonomous humanoid robot completing tasks from voice command to object manipulation in simulation.

**Independent Test**: The full project can be launched in simulation. The user gives a supported voice command, and the robot completes the multi-step task successfully without human intervention.

### Implementation for User Story 3

- [X] T020 [US3] Write content detailing the integration of VLA pipeline with perception, navigation, and manipulation stacks in `docs/module4/vla-capstone.mdx`
- [X] T021 [US3] Configure `whisper_node.py` and `planner_node.py` to run within the chosen simulation environment (e.g., Isaac Sim or Gazebo/Unity from previous modules).
- [X] T022 [US3] Provide a complete example ROS 2 launch file (`src/ros2_examples/vla_capstone.launch.py`) to start the entire VLA pipeline and simulation.
- [X] T023 [US3] Add step-by-step exercise for running the full capstone demonstration in `docs/module4/vla-capstone.mdx`
- [X] T024 [P] [US3] Create a diagram of the VLA data flow and save it to `static/img/module4/vla_pipeline_diagram.png`
- [X] T025 [US3] Embed the VLA data flow diagram into `docs/module4/vla-capstone.mdx`
- [X] T026 [P] [US3] Capture and embed a screenshot of the capstone demonstration in `static/img/module4/capstone_demo_screenshot.png`

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Improvements that affect multiple user stories

- [X] T027 Add citations to Whisper, GPT, ROS 2, and Isaac documentation in `docs/module4/vla-capstone.mdx`
- [X] T028 Review the entire chapter for clarity, grammar, and adherence to the 1500-2500 word count.
- [X] T029 Run a local Docusaurus build (`npm run build`) to validate all content, links, and assets for Module 4.
- [ ] T030 Conduct a formal technical review of the chapter content for accuracy and adherence to specified constraints (MANUAL INTERVENTION REQUIRED)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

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
# Task: "[P] [US1] Unit test for voice integration in tests/unit/test_whisper_node.py"

# Launch all models for User Story 1 together:
# Task: "[P] [US1] Prepare audio capture for whisper_node.py"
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
