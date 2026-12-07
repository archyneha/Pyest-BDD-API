import uuid
from datetime import datetime, timedelta, timezone


def unique_email(prefix: str = "qa") -> str:
    return f"{prefix}.{uuid.uuid4().hex[:10]}@example.com"


def event_payload(**overrides) -> dict:
    event_date = (datetime.now(timezone.utc) + timedelta(days=60)).replace(microsecond=0)
    payload = {
        "title": f"Automation Summit {uuid.uuid4().hex[:6]}",
        "description": "Event created by pytest-bdd automation.",
        "category": "Conference",
        "venue": "Bangalore International Centre",
        "city": "Bangalore",
        "eventDate": event_date.strftime("%Y-%m-%dT%H:%M:%S.000Z"),
        "price": 1500,
        "totalSeats": 100,
        "imageUrl": "https://example.com/banner.jpg",
    }
    payload.update(overrides)
    return payload


def booking_payload(event_id: int, quantity: int = 2, **overrides) -> dict:
    payload = {
        "eventId": event_id,
        "customerName": "Priya Sharma",
        "customerEmail": unique_email("customer"),
        "customerPhone": "+91-9876543210",
        "quantity": quantity,
    }
    payload.update(overrides)
    return payload
