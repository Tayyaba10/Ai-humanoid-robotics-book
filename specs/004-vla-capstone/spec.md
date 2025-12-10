# Feature Specification: Module 4: Vision-Language-Action (VLA) Capstone

**Feature Branch**: `004-vla-capstone`  
**Created**: 2025-12-09  
**Status**: Draft  
**Input**: User description: "Module 4 – Vision-Language-Action (VLA) Target audience: Students integrating LLMs with humanoid robotics Focus: Voice-to-action using OpenAI Whisper Cognitive planning: converting natural language commands into ROS 2 actions Multi-modal interaction: speech, gesture, vision Capstone project: autonomous humanoid completes tasks from voice command to object manipulation Success criteria: Readers can process voice commands and translate them into robot actions Readers can execute multi-step tasks in simulation and optionally on edge hardware Readers can combine perception, navigation, and manipulation pipelines Constraints: Word count: 1500–2500 per chapter Format: Markdown (MDX) Include screenshots, diagrams, and sample code Cite Whisper, GPT, ROS 2, and Isaac documentation Not building: Commercial-grade conversational AI Full ethical discussion of robotics interaction Deliverables: Sample voice-to-action integration using Whisper ROS 2 cognitive planning pipeline Capstone project demo (simulation + optional edge deployment)"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Voice-Activated Commands (Priority: P1)

A student integrates the OpenAI Whisper service into their ROS 2 project. They run a ROS 2 node that listens to a microphone, sends the audio to Whisper for transcription, and outputs the recognized text to a ROS 2 topic, forming the first step of a voice-controlled robot.

**Why this priority**: This is the foundational step of the VLA model, enabling the robot to "hear." It's the primary input method for the capstone project and a critical skill for modern human-robot interaction.

**Independent Test**: The user can run a ROS 2 node that listens to a microphone. When the user speaks a phrase, the transcribed text is published to a ROS 2 topic and can be viewed with `ros2 topic echo`.

**Acceptance Scenarios**:

1. **Given** a running ROS 2 environment with the Whisper integration node, **When** the user says "hello robot" into the microphone, **Then** the text "hello robot" is published to the `/voice_transcript` topic within 2 seconds.
2. **Given** the Whisper integration node is running, **When** there is no speech, **Then** no messages are published to the `/voice_transcript` topic.

---

### User Story 2 - Cognitive Planning and Action (Priority: P2)

A developer designs a "cognitive planner" node that subscribes to the `/voice_transcript` topic. This node parses the text command (e.g., "pick up the red cube"), identifies the intent ("pick up") and the target ("red cube"), and translates it into a sequence of ROS 2 actions to be executed by the robot's navigation and manipulation stacks.

**Why this priority**: This forms the "brain" of the operation, connecting language to action. It's the core of the cognitive architecture and the bridge between the user's command and the robot's behavior.

**Independent Test**: The user can publish a text command to the `/voice_transcript` topic and observe the planner node publishing a corresponding sequence of action goals (e.g., a navigation goal, then a manipulation goal) to the relevant action servers.

**Acceptance Scenarios**:

1. **Given** the cognitive planner node is running, **When** the message "go to the kitchen" is published to the `/voice_transcript` topic, **Then** a navigation goal with the coordinates for "kitchen" is sent to the `/navigate_to_pose` action server.
2. **Given** the cognitive planner node is running, **When** an ambiguous command like "get the thing" is published, **Then** the node publishes a status message indicating the command could not be understood.

---

### User Story 3 - Full Capstone Demonstration (Priority: P3)

A user runs the complete capstone project in Isaac Sim. They give the humanoid robot a voice command, such as "find the blue box and place it on the green table." The robot autonomously uses its vision system to locate the box, navigates to it, picks it up, finds the table, and places the box on it.

**Why this priority**: This is the culmination of all four modules, integrating perception, navigation, manipulation, and language understanding into a single, impressive demonstration of an autonomous system.

**Independent Test**: The full project can be launched in simulation. The user gives a supported voice command, and the robot completes the multi-step task successfully without human intervention.

**Acceptance Scenarios**:

1. **Given** the capstone project is running in Isaac Sim, **When** the user commands "pick up the red block", **Then** the robot successfully navigates to, grasps, and lifts the red block in at least 8 out of 10 attempts.
2. **Given** the robot is holding the red block, **When** the user commands "put it on the blue circle", **Then** the robot navigates to the blue circle and successfully places the block on it.

---

### Edge Cases

- **Speech Recognition Errors**: The system should handle cases where Whisper mis-transcribes a command. The cognitive planner could have a confidence threshold or a mechanism to ask for clarification.
- **Task Execution Failure**: The guide should discuss how to use ROS 2 action feedback to monitor task progress and how the planner should react if a sub-task (e.g., navigation or grasping) fails.
- **Whisper API Failure**: If the Whisper API is unavailable or returns an error, the system should retry the API call up to 3 times. If still unsuccessful, it should publish an error message to a ROS 2 status topic.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The chapter MUST explain how to use a speech-to-text service (specifically OpenAI Whisper) within a ROS 2 node.
- **FR-002**: The chapter MUST provide a guide for creating a cognitive planning module that parses natural language and maps it to a structured JSON/YAML action plan (a list of ordered steps, where each step contains {action_type, parameters, target_frame, and success criteria}) for ROS 2 actions.
- **FR-003**: The capstone project MUST successfully integrate the VLA pipeline with the perception and navigation stacks from previous modules.
- **FR-004**: The chapter MUST provide a complete, runnable capstone project that demonstrates a multi-step, voice-activated task in simulation.
- **FR-005**: The final content MUST be in Markdown (MDX) format, between 1500-2500 words, and include diagrams of the VLA data flow.
- **FR-006**: The ROS 2 node integrating with OpenAI Whisper MUST access the API key from environment variables at runtime.

### Key Entities *(include if feature involves data)*

- **Voice-to-Action Pipeline**: The complete, end-to-end system that captures an audio command, transcribes it to text, parses the text for intent, and generates a sequence of executable robot actions.
- **Cognitive Planner**: A high-level decision-making node that acts as the robot's "brain." It converts abstract goals from language into a structured JSON/YAML action plan (a list of ordered steps, where each step contains {action_type, parameters, target_frame, and success criteria}) for concrete, sequential tasks for the robot's subsystems.
- **Multi-modal Interaction**: A human-robot interaction paradigm that fuses information from multiple sources, such as speech, vision (gestures, object recognition), and touch, to understand user intent.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Readers can run the voice-to-action example, speak a command, and see the correctly transcribed text echoed on a ROS 2 topic with a latency of less than 3 seconds.
- **SC-002**: Readers can provide the cognitive planner with a supported text command and see the correct sequence of navigation and manipulation action goals dispatched within 1 second.
- **SC-003**: In a controlled simulation environment, the final capstone demo can successfully execute a 3-step "fetch and place" command from a voice prompt with a success rate of 80% or higher.
- **SC-004**: The final chapter passes a technical review for accuracy, and all project deliverables run without error on a system meeting the documented requirements.

## Clarifications
### Session 2025-12-09
- Q: How should the system behave if the Whisper API is unavailable or returns an error? → A: Retry the API call up to 3 times before giving up and publishing an error.
- Q: What is the structure of the output from the Cognitive Planner? → A: Use a structured JSON/YAML action plan: a list of ordered steps, where each step contains {action_type, parameters, target_frame, and success criteria}.
- Q: How should the OpenAI API key be stored and accessed by the ROS 2 node? → A: Store the OpenAI API key in environment variables and load it at runtime inside the ROS 2 node.
