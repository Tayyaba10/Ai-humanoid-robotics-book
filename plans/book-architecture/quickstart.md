# Quickstart Guide: Docusaurus Setup for the Book

**Plan**: [plan.md](./plan.md) | **Date**: 2025-12-09

## Overview

This guide provides step-by-step instructions for setting up the Docusaurus development environment for the book project. It covers initial project creation, dependency installation, and running the local development server.

## Prerequisites

-   **Node.js**: Version 18.0 or greater (LTS recommended).
-   **npm** or **Yarn**: npm (Node Package Manager) comes with Node.js. Yarn can be installed separately.
-   **Git**: Version control system, already installed and configured.

## 1. Initial Project Setup

If you are setting up the Docusaurus project for the first time:

1.  **Clone the Repository**:
    ```bash
    git clone [your-book-repository-url]
    cd [your-book-repository-name]
    ```

2.  **Install Docusaurus CLI (if not already global)**:
    ```bash
    npm install --global docusaurus # or yarn global add docusaurus
    ```

3.  **Initialize Docusaurus Project (if not already done)**:
    Navigate to the root of your book repository.
    ```bash
    npx create-docusaurus@latest . classic --typescript # or yarn create docusaurus . classic --typescript
    ```
    *   **Note**: This command should only be run once to initialize the project structure. If the Docusaurus project already exists, skip this step. The `.` indicates to initialize in the current directory. `classic` is the default theme, and `--typescript` is recommended for configuration files.

4.  **Install Dependencies**:
    ```bash
    npm install # or yarn install
    ```

## 2. Running the Local Development Server

Once the project is set up and dependencies are installed, you can run a local development server to preview your changes in real-time.

1.  **Start the Server**:
    ```bash
    npm start # or yarn start
    ```
2.  **Access in Browser**: Open your web browser and navigate to `http://localhost:3000`.
    *   The site will automatically reload as you make changes to the content and configuration.

## 3. Building for Production

To create a static build of your Docusaurus site, ready for deployment:

1.  **Build the Site**:
    ```bash
    npm run build # or yarn build
    ```
2.  **Output**: The static files will be generated in the `build/` directory at the root of your Docusaurus project. This directory contains all the static assets (HTML, CSS, JavaScript, images) required to serve your site.

## 4. Serving the Built Site Locally (Optional)

To test the production build locally before deploying:

1.  **Serve Built Site**:
    ```bash
    npm run serve # or yarn serve
    ```
    *   **Note**: This command serves the static files from the `build/` directory.

## 5. Integrating Book Content

-   Place your MDX chapter files and module folders within the `docs/` directory as structured in `data-model.md`.
-   Update `sidebar.js` to reflect the desired navigation structure.
-   Add static assets (images, diagrams) to the `static/` directory and reference them in your MDX content.

## Next Steps

-   Review `docusaurus.config.js` and `sidebar.js` for initial customization.
-   Begin migrating existing chapter content into the `docs/` structure.
-   Implement GitHub Actions for automated deployment to GitHub Pages (as detailed in `plan.md`).
