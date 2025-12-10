# API Contracts for Module 4: Vision-Language-Action (VLA) Capstone

This directory would typically contain formal API contracts (e.g., OpenAPI schemas, GraphQL schemas) if this feature involved developing external-facing APIs.

For Module 4, the "contracts" are defined by the interfaces and data structures used within the Vision-Language-Action (VLA) pipeline. These include:

1.  **OpenAI Whisper API Interface**:
    *   **Input**: Audio data (e.g., WAV format).
    *   **Output**: JSON response containing transcribed text.
    *   **Authentication**: `OPENAI_API_KEY` via environment variable.
2.  **ROS 2 `/voice_transcript` Topic**:
    *   **Message Type**: `std_msgs/String`.
    *   **Publisher**: Voice integration node.
    *   **Subscriber**: Cognitive planner node.
    *   **Content**: Plain text transcription of spoken commands.
3.  **Cognitive Planner Input/Output**:
    *   **Input**: `std_msgs/String` (transcribed voice commands) on `/voice_transcript`.
    *   **Output**: Dispatches ROS 2 Action Goals to robot subsystems.
    *   **Internal Representation**: Structured JSON/YAML action plan.
4.  **Structured Action Plan Schema**:
    *   **Format**: List of ordered steps.
    *   **Each Step**:
        *   `step`: Integer (order of execution).
        *   `action_type`: String (e.g., "navigate", "perceive_object", "pick", "place").
        *   `parameters`: JSON/YAML object (action-specific parameters, e.g., `target_location: "kitchen"`, `object_type: "red cube"`).
        *   `target_frame`: String (coordinate frame for action, e.g., "map", "robot_base_link").
        *   `success_criteria`: String (condition for successful completion of the step, e.g., "robot_at_kitchen_pose").
5.  **ROS 2 Action Interfaces**: Standard or custom ROS 2 action definitions (e.g., `NavigateToPose`, `PickObject`, `PlaceObject` from previous modules) used by the Cognitive Planner to command robot subsystems.

Therefore, no formal API contract files (like OpenAPI schemas) are generated here, as the focus is on teaching the integration of existing services and ROS 2 communication protocols for a multi-modal robotics application. The "contracts" are inherent in the chosen frameworks' communication patterns and the defined structured action plan.
