# Research Findings for Module 1: The Robotic Nervous System (ROS 2)

## Decision: Specific ROS 2 Distribution Version

-   **Decision**: ROS 2 Humble Hawksbill
-   **Rationale**: Humble Hawksbill is a Long Term Support (LTS) release of ROS 2, offering extended support and stability. It is widely adopted in the robotics community, making it a suitable choice for educational materials and ensuring reproducibility across various environments. Its widespread use also means ample documentation and community support for learners. This aligns with the previous context where Humble was referenced.
-   **Alternatives Considered**:
    *   **Galactic Geochelone**: An older release, no longer actively supported, and less suitable for new tutorials.
    *   **Iron Irwini**: A newer release, but not an LTS version. While it offers newer features, an LTS release like Humble is generally preferred for educational content to ensure a longer lifespan of the material's relevance without requiring frequent updates to match new ROS 2 versions.

## Project Type Decision

-   **Decision**: Documentation/Tutorial (Docusaurus site with embedded code and diagrams).
-   **Rationale**: This aligns directly with the overall goal of creating a book, leveraging Docusaurus for structured content delivery, code highlighting, and easy deployment to GitHub Pages. The format supports step-by-step guides and visual aids effectively.
-   **Alternatives Considered**: Direct PDF/eBook (less interactive, harder to embed live code), standalone web application (overkill for tutorial content).

## Development Environment Considerations

-   **Target Platform**: Linux (Ubuntu-based, specifically recommended for ROS 2 Humble).
-   **Rationale**: ROS 2 is primarily developed and tested on Linux, with Ubuntu being the most common distribution. This ensures the highest compatibility and fewest setup issues for readers following the tutorials.
-   **Alternatives Considered**: Windows/macOS (ROS 2 support exists but can be more complex to set up and may have performance or compatibility quirks). While cross-platform notes will be provided, the primary focus for exercises will be Ubuntu.
