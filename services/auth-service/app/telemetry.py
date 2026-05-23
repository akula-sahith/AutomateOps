import requests
from datetime import datetime

TELEMETRY_URL = "http://telemetry-service:8000/telemetry"


def send_telemetry(service, level, message, metadata={}):

    payload = {
        "service": service,
        "level": level,
        "message": message,
        "timestamp": datetime.utcnow().isoformat(),
        "metadata": metadata
    }

    try:
        requests.post(TELEMETRY_URL, json=payload)

    except Exception as e:
        print("Telemetry Error:", e)