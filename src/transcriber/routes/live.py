from fastapi import APIRouter, WebSocket, WebSocketDisconnect


router = APIRouter()


@router.websocket("/live/echo")
async def live_echo(websocket: WebSocket) -> None:
    await websocket.accept()
    await websocket.send_json({"type": "hello"})

    try:
        while True:
            message = await websocket.receive()

            if message.get("type") == "websocket.disconnect":
                break

            if message.get("text") is not None:
                await websocket.send_json(
                    {"type": "echo", "text": message["text"]}
                )
            elif message.get("bytes") is not None:
                await websocket.send_json(
                    {"type": "echo", "bytes": len(message["bytes"])}
                )
    except WebSocketDisconnect:
        pass

