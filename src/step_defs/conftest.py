"""Steps shared by all features (pytest-bdd picks up steps defined in conftest.py)."""
import parse
from pytest_bdd import given, parsers, then, when

from config.settings import DEFAULT_PASSWORD
from utils.api_client import ApiClient
from utils.data_factory import event_payload, unique_email


# ---------- helpers ----------

def register_user(client: ApiClient) -> dict:
    creds = {"email": unique_email(), "password": DEFAULT_PASSWORD}
    resp = client.post("/auth/register", json=creds)
    assert resp.status_code == 201, f"Registration failed: {resp.status_code} {resp.text}"
    return {**creds, "token": resp.json()["token"], "id": resp.json()["user"]["id"]}


# ---------- common Given ----------

@given("a registered user exists", target_fixture="user")
def registered_user(client):
    return register_user(client)


@given("I am an authenticated user", target_fixture="user")
def authenticated_user(client):
    user = register_user(client)
    client.set_token(user["token"])
    return user


@given(parsers.parse("an event exists with price {price:d} and {seats:d} total seats"))
def existing_event(client, context, created_event_ids, price, seats):
    resp = client.post("/events", json=event_payload(price=price, totalSeats=seats))
    assert resp.status_code == 201, resp.text
    event = resp.json()["data"]
    created_event_ids.append(event["id"])
    context["event"] = event


# ---------- common When ----------

@when(parsers.parse('I send a GET request to "{path}"'))
def send_get(client, context, path):
    context["response"] = client.get(path)


# ---------- common Then ----------

def _body(context):
    return context["response"].json()


@then(parsers.parse("the response status code should be {code:d}"))
def status_code_is(context, code):
    resp = context["response"]
    assert resp.status_code == code, f"Expected {code}, got {resp.status_code}: {resp.text}"


@then(parsers.parse('the response field "{field}" should be "{value}"'))
def field_equals_str(context, field, value):
    assert _body(context).get(field) == value, _body(context)


@parse.with_pattern(r"true|false")
def _parse_bool(text):
    return text == "true"


@then(parsers.parse('the response field "{field}" should be {value:bool}', extra_types={"bool": _parse_bool}))
def field_equals_bool(context, field, value):
    assert _body(context).get(field) is value, _body(context)


@then(parsers.parse('the response field "{field}" should be a boolean'))
def field_is_bool(context, field):
    assert isinstance(_body(context).get(field), bool), _body(context)


@then(parsers.parse('the response should contain field "{field}"'))
def field_present(context, field):
    assert field in _body(context), _body(context)
