from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from pydantic import BaseModel
from typing import List
import json

app = FastAPI()

# Store active websocket clients
clients: List[WebSocket] = []

# Store telemetry events temporarily
telemetry_events = []


class TelemetryEvent(BaseModel):
    service: str
    level: str
    message: str
    timestamp: str
    metadata: dict = {}


@app.get("/")
def home():
    return {"message": "Telemetry Service Running"}


@app.get("/events")
def get_events():
    return telemetry_events


@app.post("/telemetry")
async def receive_telemetry(event: TelemetryEvent):

    telemetry_events.append(event.dict())

    # Broadcast to websocket clients
    disconnected_clients = []

    for client in clients:
        try:
            await client.send_text(json.dumps(event.dict()))
        except:
            disconnected_clients.append(client)

    for client in disconnected_clients:
        clients.remove(client)

    return {"status": "received"}


@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):

    await websocket.accept()
    clients.append(websocket)

    try:
        while True:
            await websocket.receive_text()

    except WebSocketDisconnect:
        clients.remove(websocket)