from fastapi import FastAPI

from app.routers.websocket import router as websocket_router


app = FastAPI(title="LT-01 FastAPI WebSocket Practice")
app.include_router(websocket_router)

