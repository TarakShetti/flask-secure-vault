# Secure Vault Application

A lightweight, easily deployable system to securely generate, store, and manage user credentials. Built with Python, Flask, and SQLite, and containerized using Docker for consistent cross-platform deployment.

## Features
- **Secure Storage**: Credentials are encrypted before being stored in a local SQLite database.
- **Password Generation**: Built-in functionality to generate secure, 14-character passwords.
- **Dockerized**: Easily deployable via Docker and Docker Compose.
- **Lightweight UI**: Simple, clean HTML/CSS interface.

## Running with Docker (Recommended)

1. Build and start the container using Docker Compose:
   ```bash
   docker-compose up -d --build
   ```
2. Access the application in your browser at `http://localhost:5000`.

## Running Locally

1. Create a virtual environment and activate it:
   ```bash
   python -m venv venv
   # On Windows: venv\Scripts\activate
   # On macOS/Linux: source venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the application:
   ```bash
   python app.py
   ```
4. Access the application in your browser at `http://localhost:5000`.
