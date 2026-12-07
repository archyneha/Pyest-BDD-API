import re

from pytest_bdd import parsers, scenarios, then, when

from utils.data_factory import booking_payload

scenarios("bookings.feature")


def _booking(context):
    return context["response"].json()["data"]


@when(parsers.parse("I book {quantity:d} tickets for the event"))
def book_tickets(client, context, quantity):
    payload = booking_payload(context["event"]["id"], quantity=quantity)
    context["response"] = client.post("/bookings", json=payload)


@then(parsers.parse('the booking status should be "{status}"'))
def booking_status(context, status):
    assert _booking(context)["status"] == status


@then("the booking reference should start with the event title initial")
def booking_ref(context):
    ref = _booking(context)["bookingRef"]
    initial = context["event"]["title"][0].upper()
    assert re.fullmatch(rf"{initial}-[A-Z0-9]{{6}}", ref), f"Unexpected booking ref: {ref}"


@then(parsers.parse("the booking total price should be {total:d}"))
def booking_total(context, total):
    assert float(_booking(context)["totalPrice"]) == total


@then(parsers.parse("the event available seats should be {seats:d}"))
def event_seats(client, context, seats):
    resp = client.get(f"/events/{context['event']['id']}")
    assert resp.status_code == 200, resp.text
    assert resp.json()["data"]["availableSeats"] == seats
