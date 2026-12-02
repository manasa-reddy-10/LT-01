from fastapi.testclient import TestClient

from src.transcriber.api import app


client = TestClient(app)


def test_text_echo() -> None:
    with client.websocket_connect("/live/echo") as websocket:
        assert websocket.receive_json() == {"type": "hello"}
        websocket.send_text("hello")
        assert websocket.receive_json() == {
            "type": "echo",
            "text": "hello",
        }
        websocket.send_text("again")
        assert websocket.receive_json() == {
            "type": "echo",
            "text": "again",
        }


def test_binary_echo_returns_byte_count() -> None:
    with client.websocket_connect("/live/echo") as websocket:
        assert websocket.receive_json() == {"type": "hello"}
        websocket.send_bytes(b"x" * 1000)
        assert websocket.receive_json() == {
            "type": "echo",
            "bytes": 1000,
        }


def test_disconnect_is_handled() -> None:
    with client.websocket_connect("/live/echo") as websocket:
        assert websocket.receive_json() == {"type": "hello"}

