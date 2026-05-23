from fastapi import FastAPI
import httpx

from app.telemetry import send_telemetry

app = FastAPI()

PAYMENT_SERVICE = "http://payment-service:8000"
AUTH_SERVICE = "http://auth-service:8000"


@app.get("/")
def home():
    return {"message": "Gateway Service Running"}


@app.post("/payment")
async def payment(payload: dict):

    send_telemetry(
        service="gateway-service",
        level="INFO",
        message="Routing payment request",
        metadata={}
    )

    async with httpx.AsyncClient() as client:

        response = await client.post(
            f"{PAYMENT_SERVICE}/process-payment",
            json=payload
        )

    return response.json()


@app.post("/login")
async def login(payload: dict):

    send_telemetry(
        service="gateway-service",
        level="INFO",
        message="Routing login request",
        metadata={}
    )

    async with httpx.AsyncClient() as client:

        response = await client.post(
            f"{AUTH_SERVICE}/login",
            json=payload
        )

    return response.json()