# MWF-49 — LT-01 WebSocket Echo

This is an independent Jira-compliant implementation of LT-01. It was added under the required `src/transcriber` paths because the original `WebSocket_Audio_Practice` backend source was unavailable. Existing project files were preserved.

## Objective

Teach and verify the basic WebSocket lifecycle required by the later live-meeting audio pipeline.

## Endpoint

```text
ws://127.0.0.1:8200/live/echo
```

After connection, the server sends:

```json
{"type":"hello"}
```

Text input returns:

```json
{"type":"echo","text":"hello"}
```

Binary input returns the number of received bytes:

```json
{"type":"echo","bytes":1000}
```

## Run

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-mwf49.txt
uvicorn src.transcriber.api:app --reload --port 8200
```

## Test

```powershell
pytest tests/test_live_endpoints.py -q
```

The tests cover the hello message, multiple text messages on one connection, binary byte counting, and clean client disconnect handling. Browser DevTools checks are manual and are not claimed as automated results.

