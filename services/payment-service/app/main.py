from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import random
import time

from app.telemetry import send_telemetry

app = FastAPI()


class PaymentRequest(BaseModel):
    amount: float
    quantity: int


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/process-payment")
def process_payment(payment: PaymentRequest):

    # Simulated latency
    delay = random.uniform(0.5, 2.5)
    time.sleep(delay)

    send_telemetry(
        service="payment-service",
        level="INFO",
        message="Payment request received",
        metadata={
            "amount": payment.amount,
            "quantity": payment.quantity,
            "latency": delay
        }
    )

    try:

        # Intentional operational failure
        total = payment.amount / payment.quantity

        send_telemetry(
            service="payment-service",
            level="INFO",
            message="Payment processed successfully",
            metadata={
                "total": total
            }
        )

        return {
            "message": "Payment successful",
            "total": total
        }

    except ZeroDivisionError:

        send_telemetry(
            service="payment-service",
            level="ERROR",
            message="Division by zero detected",
            metadata={
                "amount": payment.amount,
                "quantity": payment.quantity
            }
        )

        raise HTTPException(
            status_code=500,
            detail="Internal payment processing failure"
        )