# Guide 9: Project Structure

[Programming foundations](README.md) · [Learning and research](../README.md)

AI adds code wherever it finds room. After a few weeks one file does everything, and every change breaks something. A clear structure tells both you and the AI where things belong.

## Contents

1. Principles
2. One repository for a full-stack app
3. The API contract
4. Flask
5. Django
6. Vue
7. Android
8. Configuration
9. Naming
10. Rules for your AI
11. Refactoring safely
12. Warning signs and exercises

---

## 1. Principles

1. **Separate three concerns:** what the user sees (UI), the rules (logic) and where data lives (data).
2. **One file, one job.** If you need "and" to describe it, consider splitting.
3. **Group by feature** once the project grows: everything about tasks together.
4. **One direction of dependency:** UI uses logic, logic uses data. Data code never imports UI.
5. **Each fact in one place:** the server address, a validation limit, a colour.
6. **Don't over-build.** A ten-file app does not need ten layers.

## 2. One repository for a full-stack app

```text
myapp/
├── backend/        Flask or Django
├── web/            Vue
├── android/        Android Studio project
├── docs/
│   ├── api.md      the contract between them
│   └── decisions.md
├── compose.yaml
├── .gitignore
├── AGENTS.md
└── README.md
```

A `README.md` should answer: what is this, what do I need, how do I run it, how do I test it, how do I deploy it.

In `decisions.md`, write short notes:

```markdown
## 2027-01-02: Session login for web, tokens for Android
Why: cookies are safer in the browser. Tokens are simpler in the app.
```

## 3. The API contract

Three programs depend on the same API. Write it down once.

```markdown
## Create task
POST /api/tasks          (login required)
Request:  { "title": string, 1 to 100 characters }
201:      { "id": number, "title": string }
401:      { "error": string }
422:      { "error": string }
```

Change the document first, then the code. Then ask AI to check that all three match it.

## 4. Flask

```text
backend/
├── app/
│   ├── __init__.py       create_app
│   ├── config.py
│   └── tasks/
│       ├── __init__.py   (empty)
│       ├── routes.py     HTTP in and out
│       └── service.py    rules, no Flask code
├── tests/
│   └── test_tasks.py
├── wsgi.py
└── requirements.txt
```

`app/__init__.py`:

```python
from flask import Flask

from .config import Config
from .tasks.routes import bp as tasks_bp
from .tasks.service import TaskService


def create_app(config=Config):
    app = Flask(__name__)
    app.config.from_object(config)
    app.extensions["tasks"] = TaskService()
    app.register_blueprint(tasks_bp, url_prefix="/api/tasks")
    return app
```

`app/config.py`:

```python
import os


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY")   # set this in production
```

`app/tasks/service.py`:

```python
class TaskService:
    """Keeps tasks in memory. A real app would use a database here."""

    def __init__(self):
        self._tasks = []

    def all(self):
        return list(self._tasks)

    def create(self, title):
        if not isinstance(title, str) or not title.strip():
            raise ValueError("title is required")
        task = {"id": len(self._tasks) + 1, "title": title.strip()}
        self._tasks.append(task)
        return task
```

`app/tasks/routes.py`:

```python
from flask import Blueprint, current_app, jsonify, request

bp = Blueprint("tasks", __name__)


def service():
    return current_app.extensions["tasks"]


@bp.get("")
def list_tasks():
    return jsonify(service().all())


@bp.post("")
def create_task():
    data = request.get_json(silent=True)
    title = data.get("title") if isinstance(data, dict) else None
    try:
        task = service().create(title)
    except ValueError as exc:
        return jsonify(error=str(exc)), 422
    return jsonify(task), 201
```

`wsgi.py`:

```python
from app import create_app

app = create_app()
```

`tests/test_tasks.py`:

```python
from app import create_app


def test_create_then_list():
    client = create_app().test_client()
    assert client.post("/api/tasks", json={"title": " Milk "}).status_code == 201
    assert client.get("/api/tasks").get_json() == [{"id": 1, "title": "Milk"}]
```

Run with `flask --app wsgi run`, test with `python -m pytest`, serve with `gunicorn wsgi:app`.

The in-memory list is not shared between Gunicorn workers. It is only a placeholder for a database. Login checks are left out to keep the example short.

## 5. Django

```text
backend/
├── config/            project settings and root urls
├── accounts/          app: users and login
├── tasks/             app: one feature
│   ├── models.py      data
│   ├── services.py    rules that change data
│   ├── views.py       HTTP in and out
│   ├── serializers.py if you use DRF
│   ├── urls.py
│   ├── admin.py
│   ├── migrations/
│   └── tests/
└── manage.py
```

Root `urls.py` only connects apps:

```python
from django.urls import include, path

urlpatterns = [
    path("api/tasks/", include("tasks.urls")),
]
```

`tasks/services.py`:

```python
from .models import Task


def create_task(*, owner, title):
    title = (title or "").strip()
    if not title:
        raise ValueError("title is required")
    return Task.objects.create(owner=owner, title=title)
```

Guidelines:

- Keep views short: read the request, call a service, return a response.
- Put queries you repeat into model managers or querysets.
- Start a new app when a feature has its own data and could be described alone.
- Create a custom user model **before** the first migration of a new project. Changing later is painful.
- For a growing project, split settings into `base.py`, `dev.py` and `prod.py`, and choose with `DJANGO_SETTINGS_MODULE`.

## 6. Vue

```text
web/src/
├── api/
│   ├── client.js      one place for fetch
│   └── tasks.js       task requests
├── components/        reusable pieces
├── composables/       reusable logic: useTasks.js
├── stores/            shared state (Pinia)
├── views/             one file per page
├── router/
├── App.vue
└── main.js
```

`api/client.js`:

```js
export async function request(path, options = {}) {
  const res = await fetch(`/api${path}`, options)
  const data = res.status === 204 ? null : await res.json().catch(() => null)
  if (!res.ok) throw new Error(data?.error ?? `HTTP ${res.status}`)
  return data
}
```

`api/tasks.js`:

```js
import { request } from './client'

export const listTasks = () => request('/tasks')
```

`composables/useTasks.js`:

```js
import { ref } from 'vue'
import { listTasks } from '../api/tasks'

export function useTasks() {
  const tasks = ref([])
  const loading = ref(false)
  const error = ref('')

  async function load() {
    loading.value = true
    error.value = ''
    try {
      tasks.value = await listTasks()
    } catch (e) {
      error.value = e.message
    } finally {
      loading.value = false
    }
  }

  return { tasks, loading, error, load }
}
```

Guidelines:

- Components receive data through **props** and report through **events**.
- Use a Pinia store only for state many pages share, such as the logged-in user.
- No `fetch` calls scattered through components.

## 7. Android

A common shape has two or three layers:

```text
UI       Composables -> ViewModel
Domain   use cases (optional, for complex rules)
Data     Repository -> remote (Retrofit) and local (Room)
```

Package by feature:

```text
com.example.myapp/
├── core/
│   ├── network/
│   ├── database/
│   └── ui/            theme, shared components
├── feature/
│   ├── tasks/
│   │   ├── TasksScreen.kt
│   │   ├── TasksViewModel.kt
│   │   └── TaskRepository.kt
│   └── login/
└── MainActivity.kt
```

The screen shows **one state object**, and sends events up:

```kotlin
data class Task(val id: Long, val title: String)

interface TaskRepository {
    suspend fun tasks(): List<Task>
}

sealed interface TasksUiState {
    data object Loading : TasksUiState
    data class Ready(val tasks: List<Task>) : TasksUiState
    data class Error(val message: String) : TasksUiState
}

class TasksViewModel(private val repository: TaskRepository) : ViewModel() {
    private val _state = MutableStateFlow<TasksUiState>(TasksUiState.Loading)
    val state: StateFlow<TasksUiState> = _state.asStateFlow()

    init { load() }

    fun load() {
        viewModelScope.launch {
            _state.value = TasksUiState.Loading
            _state.value = try {
                TasksUiState.Ready(repository.tasks())
            } catch (e: IOException) {
                TasksUiState.Error("No connection")
            }
        }
    }
}
```

```kotlin
@Composable
fun TasksScreen(viewModel: TasksViewModel) {
    val state by viewModel.state.collectAsStateWithLifecycle()
    TasksContent(state = state, onRetry = viewModel::load)
}

@Composable
fun TasksContent(state: TasksUiState, onRetry: () -> Unit) {
    when (state) {
        TasksUiState.Loading -> CircularProgressIndicator()
        is TasksUiState.Error -> Column {
            Text(state.message)
            Button(onClick = onRetry) { Text("Retry") }
        }
        is TasksUiState.Ready -> LazyColumn {
            items(state.tasks, key = { it.id }) { Text(it.title) }
        }
    }
}
```

Why split `TasksScreen` and `TasksContent`: the second one needs no ViewModel, so you can preview and test it with any state.

Notes:

- With Retrofit, also catch `HttpException` for error responses.
- A ViewModel with constructor arguments needs a factory or dependency injection, such as Hilt.
- `collectAsStateWithLifecycle` comes from `lifecycle-runtime-compose`.
- Put user-visible text in `strings.xml` in real code.

## 8. Configuration

| What | Where |
|---|---|
| Backend secrets | Environment variables or `.env` (not in Git) |
| Backend settings | One config module |
| Vue public settings | `.env` files with `VITE_` names (public!) |
| Android API address | `buildConfigField` per build type (public!) |
| Example values | `.env.example` (in Git) |

## 9. Naming

| Language | Variables and functions | Classes | Files |
|---|---|---|---|
| Python | `snake_case` | `PascalCase` | `snake_case.py` |
| JavaScript / Vue | `camelCase` | `PascalCase` | `TaskItem.vue`, `useTasks.js` |
| Kotlin | `camelCase` | `PascalCase` | `TasksViewModel.kt` |

Avoid `utils2`, `new_final`, `Manager`, `Helper` and `data`. Name things by what they do.

## 10. Rules for your AI

`AGENTS.md` (or the file your tool reads):

```markdown
# Architecture
- backend: routes only handle HTTP; rules live in services
- web: all requests go through src/api
- android: UI -> ViewModel -> Repository

# Rules
- Read docs/api.md before changing an endpoint
- Do not add a dependency without asking
- Do not create a second way to do something that already exists
- Put new code in the matching feature folder
- Run the tests after each change and report the result
- Never edit an applied migration
```

## 11. Refactoring safely

Refactoring means changing the structure, not the behaviour.

1. Commit.
2. Make sure tests cover the part you are moving. Add some if not.
3. Move **one** thing.
4. Run the tests and the app.
5. Commit.
6. Repeat.

Never mix refactoring and new features in one commit. Don't ask AI to "clean up the whole project". Ask: "Move the task rules from `views.py` into `services.py`. Change no behaviour."

## 12. Warning signs and exercises

Warning signs:

- A file over a few hundred lines that keeps growing
- The same validation written in four places
- Changing one screen breaks another
- You can't say where a feature lives
- Database code inside a UI file
- Three ways of calling the API

Exercises:

1. Draw your project's folders and write one sentence per folder.
2. Find your longest file: `git ls-files | xargs wc -l | sort -n | tail`.
3. Find one fact written in two places and fix it.
4. Write `docs/api.md` for three endpoints.

## Go deeper

- [Project invariants](../../software-design/project-invariants.md)
- [Scoping small-team apps](../../software-design/scoping-small-team-apps.md)
- [Vue 3 architecture and legacy support](../../frontend/vue/vue-3-architecture-legacy-support.md)
- [HTTP API design checklist](../../backend/apis/http-api-design-checklist.md)
- [Android project structure](../../android/README.md)

Sources and checks: written as the draft of a beginner course and kept intact; the guide was re-read against the library's deeper material and linked rather than duplicated. The layout advice was checked against the current Django, Flask, Vue and Android project conventions; no generator was run here. Source-only review: nothing in it was executed end to end on the target stack.
