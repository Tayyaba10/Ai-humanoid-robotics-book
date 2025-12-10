# Data Model / Key Entities for Module 4: Vision-Language-Action (VLA) Capstone

This section defines the core concepts and components essential for understanding and implementing the Vision-Language-Action (VLA) pipeline in humanoid robotics. These entities describe the flow from natural language commands to robot execution.

## 1. Voice-to-Action Pipeline

-   **Definition**: The complete, end-to-end system that translates a spoken audio command into a sequence of executable robot actions. It encompasses speech recognition, natural language understanding, cognitive planning, and robot control.
-   **Key Stages**:
    *   **Audio Capture**: Microphone input.
    *   **Speech-to-Text**: Converts audio to text (e.g., OpenAI Whisper).
    *   **Natural Language Understanding (NLU)**: Parses text to identify intent and entities.
    *   **Cognitive Planning**: Generates action plan.
    *   **Robot Execution**: Dispatches actions to robot subsystems.
-   **Relationship**: The overarching system that orchestrates all VLA components.

## 2. Cognitive Planner

-   **Definition**: A high-level decision-making ROS 2 node that acts as the robot's "brain" for interpreting natural language commands. It converts abstract goals into a structured, executable action plan.
-   **Properties**:
    *   **Input**: Natural language text commands (e.g., from speech-to-text).
    *   **Output**: Dispatches ROS 2 Action Goals to robot subsystems.
    *   **Logic**: Contains rules or AI models for intent recognition, entity extraction, and task decomposition.
-   **Structured Action Plan Format**:
    ```yaml
    - step: 1
      action_type: navigate
      parameters: {target_location: "kitchen"}
      target_frame: "map"
      success_criteria: "robot_at_kitchen_pose"
    - step: 2
      action_type: perceive_object
      parameters: {object_type: "red cube"}
      target_frame: "robot_base_link"
      success_criteria: "object_detected_and_localized"
    ```
-   **Relationship**: Central orchestrator, translating user intent into robot-executable steps. Interfaces with speech-to-text output and robot action servers.

## 3. Multi-modal Interaction

-   **Definition**: A human-robot interaction paradigm that integrates and processes information from multiple sensory modalities (e.g., speech, vision, gesture, touch) to achieve a more robust and natural understanding of user intent and environment.
-   **Modalities for this Capstone**:
    *   **Speech**: Via OpenAI Whisper.
    *   **Vision**: Object recognition, localization (from previous modules).
    *   **Action**: Robot's physical responses (navigation, manipulation).
-   **Relationship**: Describes the rich communication channels between human and robot, enabling more intuitive control and feedback.
