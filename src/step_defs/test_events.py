from pytest_bdd import parsers, scenarios, then, when

from utils.api_client import ApiClient
from utils.data_factory import event_payload

scenarios("events.feature")


def _track(context, created_event_ids):
    resp = context["response"]
    if resp.status_code == 201:
        created_event_ids.append(resp.json()["data"]["id"])


@when(parsers.parse('I create an event with category "{category}" and {seats:d} total seats'))
def create_event(client, context, created_event_ids, category, seats):
    context["payload"] = event_payload(category=category, totalSeats=seats)
    context["response"] = client.post("/events", json=context["payload"])
    _track(context, created_event_ids)


@when(parsers.parse('I create an event with missing field "{field}"'))
def create_event_missing_field(client, context, created_event_ids, field):
    payload = event_payload()
    payload.pop(field)
    context["response"] = client.post("/events", json=payload)
    _track(context, created_event_ids)


@when("I create an event without authentication")
def create_event_no_auth(context):
    context["response"] = ApiClient().post("/events", json=event_payload())


@then("the created event should match the request payload")
def event_matches_payload(context):
    data = context["response"].json()["data"]
    sent = context["payload"]
    assert isinstance(data["id"], int)
    for key in ("title", "description", "category", "venue", "city", "eventDate", "totalSeats", "imageUrl"):
        assert data[key] == sent[key], f"{key}: expected {sent[key]!r}, got {data[key]!r}"
    # API serialises price as a string (e.g. "1500"), so compare numerically
    assert float(data["price"]) == float(sent["price"])


@then("the created event available seats should equal total seats")
def seats_equal(context):
    data = context["response"].json()["data"]
    assert data["availableSeats"] == data["totalSeats"]
