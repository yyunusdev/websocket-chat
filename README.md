
# Python WebSocket Chat (In Progress)

This repository contains a hands-on learning project focused on real-time communication using Python WebSockets and a browser-based JavaScript client.

The project is being developed incrementally, starting with a basic WebSocket echo server and progressing toward a multi-room chat application.

## Current Implementation

- Python WebSocket server
- Browser-based JavaScript client
- Real-time connection between client and server
- Sending messages from the browser
- Echoing received messages back to the client

## Technologies

- Python
- asyncio
- websockets
- HTML
- JavaScript

## Project Structure

```text
websocket-chat/
├── server.py
├── client.html
├── PROGRESS.md
├── AGENTS.md
└── README.md
```

## How to Run Locally (Windows)

### 1. Create a virtual environment

```bash
py -m venv venv
```

### 2. Activate the environment

```bash
venv\Scripts\activate
```

### 3. Install the WebSocket library

```bash
py -m pip install websockets==17.4
```

### 4. Start the server

```bash
py server.py
```

### 5. Open the client

Open `client.html` in your browser and connect to the local WebSocket server.

## Future Development

- Multi-room chat functionality
- Communication between multiple clients
- Improved connection and message handling

## Project Status

This project is currently under development. The current version demonstrates basic WebSocket communication rather than a complete multi-room chat application.

