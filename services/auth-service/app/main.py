from fastapi import FastAPI
from pydantic import BaseModel
import random
import time

from app.telemetry import send_telemetry

app = FastAPI()


class LoginRequest(BaseModel):
    username: str
    password: str


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/login")
def login(data: LoginRequest):

    delay = random.uniform(0.2, 1.5)
    time.sleep(delay)

    send_telemetry(
        service="auth-service",
        level="INFO",
        message="User login request",
        metadata={
            "username": data.username,
            "latency": delay
        }
    )

    if data.username == "admin":

        send_telemetry(
            service="auth-service",
            level="WARNING",
            message="Suspicious admin login detected",
            metadata={
                "username": data.username
            }
        )

    return {
        "message": "Login successful"
    }