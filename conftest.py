"""Global fixtures and hooks: API client lifecycle, test-data cleanup, scenario logging."""
import pytest

from utils.api_client import ApiClient
from utils.log_manager import LogManager

log = LogManager.get_logger("tests")


# Custom fixture (function scope, the default): every scenario gets a fresh,
# unauthenticated API client, so no token leaks between scenarios.
@pytest.fixture
def client():
    return ApiClient()


# Scenario-scoped scratchpad shared between steps (last response, created event, ...).
@pytest.fixture
def context():
    return {}


@pytest.fixture
def created_event_ids():
    return []


# autouse: runs for every scenario. Code after `yield` is teardown: delete the events
# the scenario created, keeping the user sandbox tidy.
@pytest.fixture(autouse=True)
def _cleanup_events(client, created_event_ids):
    yield
    for event_id in created_event_ids:
        client.delete(f"/events/{event_id}")


# Predefined pytest-bdd hooks: mark where each scenario starts and ends in the log.
def pytest_bdd_before_scenario(request, feature, scenario):
    log.info("===== START scenario: %s (feature: %s) =====", scenario.name, feature.name)


def pytest_bdd_after_scenario(request, feature, scenario):
    log.info("===== END scenario: %s =====", scenario.name)


# Predefined pytest-bdd hook: called automatically when a Given/When/Then step raises.
def pytest_bdd_step_error(request, feature, scenario, step, step_func, step_func_args, exception):
    log.error("Step failed: '%s' in scenario '%s': %s", step.name, scenario.name, exception)
