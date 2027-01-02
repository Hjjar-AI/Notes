# Guide 7: Testing

[Programming foundations](README.md) · [Learning and research](../README.md)

A test is code that checks your code. When AI changes many files, tests tell you what broke before your users do.

## Contents

1. Why it matters
2. Kinds of tests
3. How to write one good test
4. What to test
5. Python with pytest
6. Testing Flask
7. Testing Django
8. Testing Vue
9. End-to-end tests with Playwright
10. Testing Android
11. Growing an existing test suite
12. AI and tests
13. Automatic testing on GitHub
14. Manual testing
15. Cheat sheet

---

## 1. Why it matters

- You can change code without fear.
- A fixed bug stays fixed.
- Tests show how the code should behave.
- They catch AI "improvements" that remove features.

Tests can't prove there are no bugs. They prove the cases you checked.

## 2. Kinds of tests

| Kind | Checks | Speed | How many |
|---|---|---|---|
| Unit | One function or class | Very fast | Many |
| Integration | Parts together, such as API + database | Medium | Some |
| End-to-end (UI) | The app as a user sees it | Slow, can be flaky | Few, for key paths |

## 3. How to write one good test

Use three steps: **Arrange, Act, Assert**.

```python
def total_price(items):
    return sum(item["cents"] * item["qty"] for item in items)


def test_total_price_multiplies_by_quantity():
    items = [{"cents": 250, "qty": 2}]      # arrange
    result = total_price(items)             # act
    assert result == 500                    # assert
```

A good test:

- Has a name that says the behaviour.
- Checks one idea.
- Gives the same result every time.
- Does not depend on other tests or their order.
- Does not use the real database, network or current time by accident.
- Fails with a message you can understand.

## 4. What to test

Start with what would hurt most if broken:

1. Login and permissions
2. Saving, editing and deleting data
3. Money or scores and other calculations
4. Input validation
5. Bugs you already fixed

For each feature, think of:

| Case | Example |
|---|---|
| Normal | A valid title |
| Empty | `""`, empty list |
| Only spaces | `"   "` |
| Boundary | Exactly 100 characters, then 101 |
| Wrong type | A number instead of text |
| Missing | Field not sent |
| Duplicate | Same email twice |
| Not yours | Another user's item |
| Failure | Network down, server error |
| Repeated | Button tapped twice |

## 5. Python with pytest

```bash
pip install pytest pytest-cov
```

pytest finds files named `test_*.py` and functions starting with `test_`.

`validators.py`:

```python
def clean_title(title):
    if not isinstance(title, str):
        raise TypeError("title must be text")
    title = title.strip()
    if not title:
        raise ValueError("title is required")
    if len(title) > 100:
        raise ValueError("title is too long")
    return title
```

`test_validators.py`:

```python
import pytest

from validators import clean_title


def test_spaces_are_trimmed():
    assert clean_title("  Buy milk  ") == "Buy milk"


@pytest.mark.parametrize("bad", ["", "   ", "x" * 101])
def test_bad_titles_are_rejected(bad):
    with pytest.raises(ValueError):
        clean_title(bad)


def test_exactly_100_characters_is_allowed():
    assert len(clean_title("x" * 100)) == 100


def test_number_is_rejected():
    with pytest.raises(TypeError):
        clean_title(5)
```

```bash
python -m pytest            # run all
python -m pytest -v         # show names
python -m pytest -x         # stop at first failure
python -m pytest -k title   # only tests matching a word
python -m pytest --lf       # only last failures
python -m pytest --cov=. --cov-report=term-missing
```

**Fixtures** prepare things for tests:

```python
import pytest


@pytest.fixture
def sample_items():
    return [{"cents": 100, "qty": 1}]


def test_has_one_item(sample_items):
    assert len(sample_items) == 1
```

## 6. Testing Flask

Create the app in a function so each test gets a fresh one.

`shop.py`:

```python
from flask import Flask, jsonify, request


def create_app():
    app = Flask(__name__)
    tasks = []

    @app.get("/api/tasks")
    def list_tasks():
        return jsonify(tasks)

    @app.post("/api/tasks")
    def add_task():
        data = request.get_json(silent=True) or {}
        title = str(data.get("title", "")).strip()
        if not title:
            return jsonify(error="title is required"), 422
        task = {"id": len(tasks) + 1, "title": title}
        tasks.append(task)
        return jsonify(task), 201

    return app
```

`test_shop.py`:

```python
import pytest

from shop import create_app


@pytest.fixture
def client():
    app = create_app()
    app.config["TESTING"] = True
    return app.test_client()


def test_new_app_has_no_tasks(client):
    assert client.get("/api/tasks").get_json() == []


def test_added_task_is_listed(client):
    res = client.post("/api/tasks", json={"title": "Buy milk"})
    assert res.status_code == 201
    titles = [t["title"] for t in client.get("/api/tasks").get_json()]
    assert titles == ["Buy milk"]


def test_empty_title_is_rejected(client):
    res = client.post("/api/tasks", json={"title": "  "})
    assert res.status_code == 422
    assert client.get("/api/tasks").get_json() == []
```

## 7. Testing Django

Django creates a separate test database for you.

This assumes a `Task` model with `owner` and `title`, and a view at `/api/tasks/<id>` that only returns your own tasks.

`tasks/tests.py`:

```python
from django.contrib.auth import get_user_model
from django.test import TestCase

from .models import Task


class TaskPermissionTests(TestCase):
    def setUp(self):
        User = get_user_model()
        self.ana = User.objects.create_user("ana", password="test-pass-123")
        self.omar = User.objects.create_user("omar", password="test-pass-123")
        self.task = Task.objects.create(owner=self.ana, title="Private")

    def test_owner_can_read(self):
        self.client.force_login(self.ana)
        response = self.client.get(f"/api/tasks/{self.task.pk}")
        self.assertEqual(response.status_code, 200)

    def test_other_user_cannot_read(self):
        self.client.force_login(self.omar)
        response = self.client.get(f"/api/tasks/{self.task.pk}")
        self.assertEqual(response.status_code, 404)

    def test_visitor_cannot_read(self):
        response = self.client.get(f"/api/tasks/{self.task.pk}")
        self.assertIn(response.status_code, (401, 403))
```

```bash
python manage.py test
```

If you prefer pytest, install `pytest-django`.

## 8. Testing Vue

```bash
npm install -D vitest @vue/test-utils jsdom
```

Add to `vite.config.js`, inside `defineConfig({ ... })`:

```text
test: { environment: 'jsdom' },
```

`src/components/TaskItem.vue`:

```vue
<script setup>
defineProps({ task: { type: Object, required: true } })
const emit = defineEmits(['toggle'])
</script>

<template>
  <label>
    <input type="checkbox" :checked="task.done" @change="emit('toggle', task.id)" />
    <span>{{ task.title }}</span>
  </label>
</template>
```

`src/components/TaskItem.spec.js`:

```js
import { describe, it, expect } from 'vitest'
import { mount } from '@vue/test-utils'
import TaskItem from './TaskItem.vue'

const task = { id: 7, title: 'Buy milk', done: false }

describe('TaskItem', () => {
  it('shows the title', () => {
    const wrapper = mount(TaskItem, { props: { task } })
    expect(wrapper.text()).toContain('Buy milk')
  })

  it('tells the parent which task was toggled', async () => {
    const wrapper = mount(TaskItem, { props: { task } })
    await wrapper.find('input').trigger('change')
    expect(wrapper.emitted('toggle')).toEqual([[7]])
  })
})
```

```bash
npx vitest          # watch mode
npx vitest run      # once
```

Test what the user sees and what the component sends out, not its private variables.

## 9. End-to-end tests with Playwright

```bash
npm init playwright@latest
```

```js
import { test, expect } from '@playwright/test'

test('a user can add a task', async ({ page }) => {
  await page.goto('http://localhost:5173')
  await page.getByLabel('Title').fill('Buy milk')
  await page.getByRole('button', { name: 'Add' }).click()
  await expect(page.getByText('Buy milk')).toBeVisible()
})
```

Adjust labels and addresses to your app. Your servers must be running. Write these only for the few paths that must never break, and avoid fixed waiting times.

## 10. Testing Android

| Folder | Runs on | For |
|---|---|---|
| `src/test` | Your computer | Logic, ViewModels. Fast |
| `src/androidTest` | Emulator or phone | UI, database, Android features |

```bash
./gradlew test
./gradlew connectedAndroidTest
```

### Unit test

```kotlin
fun validateTitle(title: String): String? = when {
    title.isBlank() -> "Title is required"
    title.length > 100 -> "Title is too long"
    else -> null
}
```

```kotlin
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNull
import org.junit.Test

class TitleTest {
    @Test
    fun blankTitleIsRejected() {
        assertEquals("Title is required", validateTitle("   "))
    }

    @Test
    fun exactlyOneHundredCharactersIsAllowed() {
        assertNull(validateTitle("x".repeat(100)))
    }
}
```

### Make code testable

Put logic outside Activities and Composables. Give a class what it needs from outside, so a test can pass a fake.

```kotlin
interface TaskRepository {
    suspend fun titles(): List<String>
}

class FakeTaskRepository(private val items: List<String>) : TaskRepository {
    override suspend fun titles() = items
}
```

For coroutines use `runTest` from `kotlinx-coroutines-test`. ViewModels that use `viewModelScope` also need the main dispatcher replaced with a test dispatcher (`Dispatchers.setMain`).

### Compose UI test

```kotlin
@Composable
fun Counter() {
    var count by remember { mutableIntStateOf(0) }
    Column {
        Text("Count: $count")
        Button(onClick = { count++ }) { Text("Add") }
    }
}
```

```kotlin
class CounterTest {
    @get:Rule
    val compose = createComposeRule()

    @Test
    fun tappingAddIncreasesCount() {
        compose.setContent { Counter() }
        compose.onNodeWithText("Add").performClick()
        compose.onNodeWithText("Count: 1").assertIsDisplayed()
    }
}
```

If Android Studio marks an API as deprecated, use the replacement it suggests for your version.

### Database test

Use Room's in-memory database in `androidTest`, so every test starts empty. Test insert, query, update, delete and each migration.

## 11. Growing an existing test suite

To double or triple a suite such as the one in Quiz-Android, don't just ask for "more tests".

1. Run the current tests. Fix or note the failing ones first.
2. Commit.
3. List every behaviour of the app in plain words.
4. Mark which behaviours already have a test.
5. Fill gaps by risk, using the case table in section 4.
6. Add a few tests at a time, run, commit.
7. Check new tests by breaking the code.

If your quiz app has these features, they are good candidates:

| Area | Cases |
|---|---|
| Scoring | All right, all wrong, mixed, skipped, answered twice |
| Navigation | First question, last question, back button |
| Data | Empty quiz, one question, very long text, broken file |
| Timer | Reaches zero, paused, app in background |
| State | Screen rotation, app killed and reopened |
| Language | Right-to-left text, missing translation |

A larger number of tests is only useful if each one can fail for a real reason.

## 12. AI and tests

Good prompts:

- "List the behaviours of this file. Don't write tests yet."
- "Write tests for these cases. Do not change the app code."
- "For each test, say which bug would make it fail."

Warning signs:

- No assertion, or `assert True`
- The test repeats the code's own formula to compute the expected value
- Everything is mocked, so nothing real runs
- The test was changed to match a bug
- Tests skipped or disabled

**The break-it check:** change `>` to `>=`, remove a permission check or return an empty list. Run the tests. If all still pass, they are too weak. Then undo your change.

**Red, then green:** for a bug, first write a test that fails, then fix the code and see it pass.

## 13. Automatic testing on GitHub

`.github/workflows/tests.yml`:

```yaml
name: tests
on: [push, pull_request]

jobs:
  python:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
      - uses: actions/setup-python@v6
        with:
          python-version: "3.13"
      - run: pip install -r requirements.txt pytest
      - run: python -m pytest
```

Use the Python version your project uses, and check for newer action versions. Keep real secrets out of workflow files.

## 14. Manual testing

Before each release, go through a short written list on a real device:

- [ ] Install fresh, and also update over the old version
- [ ] Sign up, log in, log out
- [ ] Add, edit, delete
- [ ] Airplane mode
- [ ] Rotate the screen
- [ ] Dark mode and large font
- [ ] Double-tap buttons
- [ ] Very long text

## 15. Cheat sheet

```text
PYTHON    python -m pytest -v | -x | --lf | -k word
DJANGO    python manage.py test
VUE       npx vitest run
E2E       npx playwright test
ANDROID   ./gradlew test | ./gradlew connectedAndroidTest
HABIT     arrange, act, assert; one idea per test; break the code to check the test
```

## Go deeper

- [Testing Django and Flask with pytest](../../backend/testing/testing-django-and-flask-with-pytest.md)
- [Verification, test scope and evidence](../../verification-and-recovery/verification-test-scope-evidence-and-recovery.md)
- [Test-failure method](../../vibe-coding/test-failure-method.md)
- [GitHub Actions](../../git/github-actions/README.md)

Sources and checks: written as the draft of a beginner course and kept intact; the guide was re-read against the library's deeper material and linked rather than duplicated. Test commands and patterns were checked against the current pytest, Vitest, Playwright and Android testing documentation. No test suite was run here; the CI fragment is syntax-checked only. Source-only review: nothing in it was executed end to end on the target stack.
