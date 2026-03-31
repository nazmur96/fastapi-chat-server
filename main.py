from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"project": "fastapi-chat-server is running"}

# Simple WebSocket example
from fastapi import WebSocket
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await websocket.accept()
    await websocket.send_text("WebSocket connected")
    await websocket.close()
