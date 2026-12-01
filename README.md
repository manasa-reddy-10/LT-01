# LT-01 FastAPI WebSocket Practice

An independent practice implementation of a FastAPI WebSocket echo backend. The original LT-01 backend source was not recoverable from the available project folder or Git metadata, so this implementation is explicitly rebuilt and is not presented as the original code.

## Purpose

The backend demonstrates connection lifecycle handling and two WebSocket payload types:

- text messages are echoed as JSON;
- binary messages return their byte count;
- every accepted connection receives a JSON confirmation;
- client disconnects are handled without an application error.

## Architecture

```text
FastAPI application
  └── WebSocket router
        └── /live/echo
              ├── accept connection
              ├── send JSON welcome message
              ├── receive text or bytes
              └── send JSON response
```

## Project structure

```text
app/
├── main.py                 FastAPI application and router registration
└── routers/
    └── websocket.py        WebSocket endpoint and message handling
tests/
└── test_websocket.py       FastAPI TestClient coverage
requirements.txt
.gitignore
README.md
```

## Technologies

- Python
- FastAPI
- Uvicorn
- pytest
- FastAPI TestClient

## Installation

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run the server

```powershell
uvicorn app.main:app --reload --port 8200
```

The WebSocket endpoint is `ws://127.0.0.1:8200/live/echo`.

## Message examples

On connection, the server sends:

```json
{"type":"connection","status":"connected","endpoint":"/live/echo"}
```

For a text message such as `hello`, it sends:

```json
{"type":"text","message":"hello"}
```

For a binary payload of 11 bytes, it sends:

```json
{"type":"binary","byte_count":11}
```

## Run tests

```powershell
python -m pytest -q
```

The test suite covers the welcome message, text handling, binary byte counts, multiple messages on one connection, and client disconnection.

## Limitations

- This is a rebuilt practice backend, not recovered original LT-01 source.
- It does not persist messages or audio.
- It does not authenticate clients.
- It does not implement audio decoding, transcription, streaming backpressure, or production connection management.

