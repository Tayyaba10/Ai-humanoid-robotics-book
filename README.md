# AI Humanoid Robotics Book

This repository contains the source code and content for the "AI Humanoid Robotics Book," a Docusaurus-based book that explores the intersection of AI and humanoid robotics.

## About This Book

This book is designed for advanced undergraduate/graduate students, educators, and makers who are interested in learning about the software and AI that power modern humanoid robots. It covers topics such as:

*   **Module 1: The Robotic Nervous System (ROS 2)**: Fundamentals of ROS 2, including nodes, topics, services, and URDF.
*   **Module 2: The Digital Twin (Gazebo & Unity)**: Physics-based simulation with Gazebo and high-fidelity visualization with Unity.
*   **Module 3: The AI-Robot Brain (NVIDIA Isaac)**: AI perception, navigation, and sim-to-real robotics with NVIDIA Isaac.
*   **Module 4: Vision-Language-Action (VLA) Capstone**: A capstone project integrating voice commands with robot actions using OpenAI Whisper and a cognitive planner.

## Getting Started

To get started with this project locally, you'll need to have Node.js and npm installed.

### Prerequisites

*   Node.js (v18 or higher)
*   npm

### Local Development

1.  Clone this repository:
    ```bash
    git clone https://github.com/Tayyaba10/Ai-humanoid-robotics-book.git
    cd Ai-humanoid-robotics-book
    ```
2.  Install dependencies:
    ```bash
    npm install
    ```
3.  Start the development server:
    ```bash
    npm start
    ```
    This will open a local development server at `http://localhost:3000`.

## Deployment

This Docusaurus site is automatically deployed to GitHub Pages whenever changes are pushed to the `main` branch, using the workflow defined in `.github/workflows/deploy.yml`.

The live site is available at:
[https://Tayyaba10.github.io/ai-humanoid-robotics-book/](https://Tayyaba10.github.io/ai-humanoid-robotics-book/)
