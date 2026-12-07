# EventHub API Tests (pytest + pytest-bdd)

BDD API automation for the [EventHub API](https://api.eventhub.rahulshettyacademy.com/api/docs/).

## Setup
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # optional, defaults point at production
```

## Run
```bash
pytest                                   # all scenarios
pytest -m smoke                          # tag filter (smoke, negative, auth, events, bookings, health, config)
pytest -m "events and not negative"
```
HTML report: `reports/report.html` (generated on every run).

Logs: every request and scenario start/end is logged to the console and appended to `logs/test_execution.log` (level via `LOG_LEVEL` in `.env`, default `INFO`). pytest captures console output; add `-s` to see it live.

## Layout
```
src/
  features/                     Gherkin scenarios, one file per API section
  step_defs/                    Step definitions (one test_*.py per feature)
  step_defs/conftest.py         Shared steps (auth, status code, field checks)
  config/settings.py            Settings from .env / environment
  utils/api_client.py           requests.Session wrapper with bearer-token support
  utils/data_factory.py         Unique test data (emails, event & booking payloads)
  utils/log_manager.py          LogManager singleton (console + logs/test_execution.log)
conftest.py                     Fixtures (client, context, cleanup) and logging hooks
pytest.ini                      Adds src/ to the import path
```

## Coverage (one endpoint per section)
| Section  | Endpoint          | Scenarios |
|----------|-------------------|-----------|
| Auth     | POST /auth/login  | valid login, wrong password, unregistered email |
| Events   | POST /events      | create, missing field, no token |
| Bookings | POST /bookings    | book tickets (price, ref, seat decrement), invalid quantity 0/11 |
| Health   | GET /health       | status ok, DB connected |
| Config   | GET /config       | feature flag type |

Each scenario registers a fresh user (isolated sandbox), and created events are deleted on teardown.

## Live API vs Swagger docs
- `/events` and `/bookings` require a Bearer token (Swagger doesn't mark them as secured).
- Login with an unknown email returns **400** "Invalid email or password", not 404.
- Wrong password message is "Invalid email or password", not "Invalid credentials".
- `bookingRef` is `<event title initial>-XXXXXX`, not `EVT-XXXXXX`.
- `price` is returned as a string (e.g. `"1500"`).
