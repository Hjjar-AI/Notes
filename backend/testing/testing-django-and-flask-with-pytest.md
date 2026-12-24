# Testing Django and Flask with pytest

- [What to test and at which level](#what-to-test-and-at-which-level)
- [pytest basics](#pytest-basics)
- [Django with pytest-django](#django-with-pytest-django)
- [Flask](#flask)
- [Make tests reliable](#make-tests-reliable)
- [Coverage](#coverage)

Editor setup is in [Python environments and testing in VS Code](../../ide/python-environments-and-testing-in-vscode.md). Test results are evidence only for what they actually ran; record which command you executed and what it covered.

## What to test and at which level

| Level | Speed | Covers | Use for |
| --- | --- | --- | --- |
| Unit | Very fast | A function or class in isolation | Calculations, validation, parsing |
| Integration | Fast to moderate | App code with a real test database | Views, serializers, permissions, queries |
| End to end | Slow | A browser or client against a running stack | A few critical user journeys |

Prioritize behavior that would hurt if broken: permissions, money or clinical calculations, data imports, migrations and anything involving state changes. A permission test should assert that the wrong user is **denied**, not only that the right user succeeds.

## pytest basics

```python
# tests/test_math.py
import pytest

def add(a, b):
    return a + b

def test_add():
    assert add(2, 3) == 5

@pytest.mark.parametrize("a,b,expected", [(0, 0, 0), (-1, 1, 0), (2, 2, 4)])
def test_add_cases(a, b, expected):
    assert add(a, b) == expected

def test_raises():
    with pytest.raises(ZeroDivisionError):
        1 / 0
```

Fixtures provide setup:

```python
@pytest.fixture
def sample_user():
    return {"name": "test-user", "role": "viewer"}

def test_role(sample_user):
    assert sample_user["role"] == "viewer"
```

Share fixtures through `tests/conftest.py`; pytest discovers it automatically.

## Django with pytest-django

```bash
python -m pip install pytest pytest-django
```

`pyproject.toml`:

```toml
[tool.pytest.ini_options]
DJANGO_SETTINGS_MODULE = "project.settings"
python_files = ["tests.py", "test_*.py", "*_tests.py"]
testpaths = ["tests"]
```

Tests that touch the database need the `django_db` mark. pytest-django creates a separate test database and rolls each test back.

```python
# tests/test_views.py
import pytest
from django.contrib.auth import get_user_model
from django.urls import reverse

User = get_user_model()

@pytest.fixture
def user(db):
    return User.objects.create_user(username="alice", password="synthetic-password")

@pytest.mark.django_db
def test_login_required_redirects(client):
    response = client.get(reverse("dashboard"))
    assert response.status_code == 302

@pytest.mark.django_db
def test_dashboard_for_signed_in_user(client, user):
    client.force_login(user)
    response = client.get(reverse("dashboard"))
    assert response.status_code == 200
```

`dashboard` is an example URL name; use one from your project. The `db` and `client` fixtures come from pytest-django. Use obviously synthetic data in tests, never real records.

Additional tools:

| Need | Tool |
| --- | --- |
| Build model instances | `factory_boy` or plain `Model.objects.create()` helpers |
| Count queries | `django_assert_num_queries` fixture, to catch N+1 regressions |
| Override settings | `settings` fixture: `settings.DEBUG = False` |
| API tests | Django REST framework's `APIClient` |
| Real database engine | Point test settings at PostgreSQL if production uses it. SQLite can hide differences; see [Database choice for Django](../databases/database-choice-for-django.md). |

## Flask

Use an application factory so each test can create its own configured app.

```python
# tests/conftest.py
import pytest
from myapp import create_app

@pytest.fixture
def app(tmp_path):
    app = create_app({
        "TESTING": True,
        "DATABASE": str(tmp_path / "test.sqlite3"),
        "SECRET_KEY": "test-only",
    })
    yield app

@pytest.fixture
def client(app):
    return app.test_client()
```

```python
# tests/test_api.py
def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200

def test_requires_login(client):
    response = client.post("/records", json={"name": "x"})
    assert response.status_code in (401, 403)
```

A per-test temporary database (`tmp_path`) keeps tests independent. `myapp` and `create_app` are placeholders for your package. See [Self-hosting a Flask web app](../flask/self-hosting-a-flask-web-app.md) for the app structure these examples assume.

## Make tests reliable

- Each test creates what it needs and does not depend on test order.
- Do not call live external services. Replace them with a fake or `unittest.mock.patch`, and test the boundary with a small number of explicit integration checks.
- Freeze or inject time instead of reading the clock in logic that depends on it.
- Fix the cause of a flaky test; do not retry it into passing.
- Tests should fail without the change they cover. When fixing a bug, write the failing test first and watch it fail.
- Keep slow tests behind a marker: `@pytest.mark.slow`, then run `python -m pytest -m "not slow"` for quick feedback.

Useful commands:

```bash
python -m pytest -x --lf              # stop at first failure, rerun last failures
python -m pytest -k "login and not slow"
python -m pytest --durations=10       # show the slowest tests
python -m pytest -p no:randomly       # disable random ordering if that plugin is installed
```

## Coverage

```bash
python -m pip install pytest-cov
python -m pytest --cov=myapp --cov-report=term-missing
```

Coverage shows which lines ran, not whether they were checked. Use `term-missing` to find untested branches, and treat a number as a prompt to look, not a goal. Add the test command to CI as shown in the [GitHub Actions cheat sheet](../../git/github-actions/github-actions-cheat-sheet.md#minimal-workflow).

[Backend index](../README.md)
