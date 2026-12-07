import re

from pytest_bdd import parsers, scenarios, then, when

from utils.data_factory import unique_email

scenarios("auth.feature")

JWT_PATTERN = re.compile(r"^[\w-]+\.[\w-]+\.[\w-]+$")


@when("the user logs in with valid credentials")
def login_valid(client, context, user):
    context["response"] = client.post(
        "/auth/login", json={"email": user["email"], "password": user["password"]}
    )


@when(parsers.parse('the user logs in with password "{password}"'))
def login_with_password(client, context, user, password):
    context["response"] = client.post(
        "/auth/login", json={"email": user["email"], "password": password}
    )


@when("I log in with an unregistered email")
def login_unregistered(client, context):
    context["response"] = client.post(
        "/auth/login", json={"email": unique_email("ghost"), "password": "secret123"}
    )


@then("the response should contain a JWT token")
def has_jwt(context):
    token = context["response"].json().get("token", "")
    assert JWT_PATTERN.match(token), f"Not a JWT: {token!r}"


@then("the response user email should match the registered user")
def email_matches(context, user):
    assert context["response"].json()["user"]["email"] == user["email"]
