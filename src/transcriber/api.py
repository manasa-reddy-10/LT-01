from fastapi import FastAPI

from src.transcriber.routes.live import router as live_router


app = FastAPI(title="MWF-49 WebSocket Echo")
app.include_router(live_router)

