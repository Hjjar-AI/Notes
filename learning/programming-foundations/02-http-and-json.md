# Guide 2: HTTP, Status Codes and JSON

[Programming foundations](README.md) · [Learning and research](../README.md)

Your Android app, your Vue pages and your Flask or Django server all talk using HTTP, and they usually exchange JSON. Learn this once and it helps in every project.

## Contents

1. Client and server
2. Anatomy of a URL
3. The request and the response
4. Methods
5. Status codes
6. Headers
7. JSON
8. Designing an API
9. A complete Flask API
10. The same ideas in Django
11. Calling the API from Vue
12. Calling the API from Android
13. Testing with curl and browser tools
14. CORS
15. HTTPS, timeouts and retries
16. Exercises
17. Cheat sheet

---

## 1. Client and server

The **client** asks. The **server** answers. The browser and your Android app are clients. Flask and Django are servers.

```text
Client  ---- request ---->  Server  ----> Database
Client  <--- response ----  Server  <----
```

The server never starts a normal HTTP conversation. The client always asks first. Each request stands alone: the server does not remember the previous one unless the client sends something that identifies it, such as a cookie or a token.

## 2. Anatomy of a URL

```text
https://api.example.com:443/api/tasks/42?done=false&page=2#top
\___/   \_____________/ \_/ \__________/ \______________/ \_/
scheme        host      port    path          query      fragment
```

- **Scheme**: `http` or `https`.
- **Host**: a domain or an IP address.
- **Port**: usually hidden. 80 for HTTP, 443 for HTTPS.
- **Path**: which thing you want.
- **Query**: extra options, `key=value` pairs joined with `&`.
- **Fragment**: used only by the browser. It is not sent to the server.

Never put passwords or tokens in the query. URLs end up in logs and history.

## 3. The request and the response

A raw request:

```http
POST /api/tasks HTTP/1.1
Host: api.example.com
Content-Type: application/json
Accept: application/json
Authorization: Bearer abc123

{"title": "Buy milk"}
```

It has a **method**, a **path**, **headers**, an empty line and an optional **body**.

A raw response:

```http
HTTP/1.1 201 Created
Content-Type: application/json
Location: /api/tasks/7

{"id": 7, "title": "Buy milk", "done": false}
```

It has a **status code**, **headers** and an optional **body**.

## 4. Methods

| Method | Use | Example | Safe | Idempotent |
|---|---|---|---|---|
| GET | Read | `GET /api/tasks` | Yes | Yes |
| POST | Create or trigger an action | `POST /api/tasks` | No | No |
| PUT | Replace completely | `PUT /api/tasks/7` | No | Yes |
| PATCH | Change part | `PATCH /api/tasks/7` | No | Not guaranteed |
| DELETE | Remove | `DELETE /api/tasks/7` | No | Yes |
| HEAD | Like GET, headers only | | Yes | Yes |
| OPTIONS | Ask what is allowed | | Yes | Yes |

- **Safe** means it should not change anything. Never delete data with a GET: link previews and crawlers follow GET links.
- **Idempotent** means doing it twice has the same effect as once. Retrying a POST may create two orders.

## 5. Status codes

The first digit tells the family.

| Family | Meaning |
|---|---|
| 1xx | Information |
| 2xx | Success |
| 3xx | Go somewhere else, or use your cache |
| 4xx | The client's request has a problem |
| 5xx | The server failed |

### The ones you will meet

| Code | Name | When | What to check |
|---|---|---|---|
| 200 | OK | Normal success | |
| 201 | Created | Something new was made | |
| 204 | No Content | Success, empty body | Don't try to parse JSON |
| 301 | Moved Permanently | Address changed for good | Browsers cache it strongly |
| 302 | Found | Temporary redirect | API redirecting to a login page? |
| 304 | Not Modified | Cached copy is still good | |
| 307 / 308 | Redirect, same method | Temporary / permanent | |
| 400 | Bad Request | Request is malformed | JSON syntax, required fields, `ALLOWED_HOSTS` in Django |
| 401 | Unauthorized | Not logged in or bad token | Is the header or cookie sent? Expired? |
| 403 | Forbidden | Known, but not allowed | Permissions, CSRF token |
| 404 | Not Found | No such route or item | Spelling, trailing slash, ID |
| 405 | Method Not Allowed | Route exists, wrong method | GET used where POST is needed |
| 409 | Conflict | Clashes with current state | Duplicate email, old version |
| 413 | Content Too Large | Upload too big | Server and Nginx limits |
| 415 | Unsupported Media Type | Wrong content type | `Content-Type: application/json` |
| 422 | Unprocessable Content | Well formed but invalid values | Validation rules |
| 429 | Too Many Requests | Rate limit | Wait, then retry |
| 500 | Internal Server Error | Bug in the server | Server log |
| 502 | Bad Gateway | Proxy can't get a good answer | Is Gunicorn running? |
| 503 | Service Unavailable | Temporarily down or overloaded | |
| 504 | Gateway Timeout | Backend too slow | Slow query or external call |

**401 or 403?** 401 means "I don't know who you are". 403 means "I know, and the answer is no".

**A common bad habit:** returning 200 with `{"success": false}`. Use the real status code, so every client and tool understands it.

## 6. Headers

| Header | Direction | Meaning |
|---|---|---|
| `Content-Type` | Both | Format of the body |
| `Accept` | Request | Format the client wants |
| `Authorization` | Request | Credentials, for example `Bearer TOKEN` |
| `Cookie` | Request | Cookies the browser stored |
| `Set-Cookie` | Response | Ask the browser to store a cookie |
| `Location` | Response | Where to go, or where the new item is |
| `Cache-Control` | Both | Caching rules |
| `Origin` | Request | Which site the browser request came from |
| `Access-Control-Allow-Origin` | Response | Which origin may read the answer |
| `User-Agent` | Request | Client name and version |

Header names are not case sensitive.

## 7. JSON

JSON is a text format for data.

```json
{
  "id": 7,
  "title": "Buy milk",
  "done": false,
  "priority": 2.5,
  "due": "2027-01-15",
  "note": null,
  "tags": ["home", "shopping"],
  "owner": { "id": 3, "name": "Sam" }
}
```

Six types: object `{}`, array `[]`, string, number, `true`/`false`, `null`.

### Rules that trip people up

```text
{'title': 'x'}          wrong: single quotes
{title: "x"}            wrong: key without quotes
{"a": 1, "b": 2,}       wrong: trailing comma
{"done": False}         wrong: Python spelling, use false
{"x": undefined}        wrong: not a JSON value
// comment              wrong: no comments
```

### Good habits

- Dates as ISO 8601 strings: `"2027-01-15T14:30:00Z"`. The `Z` means UTC.
- Money as whole cents: `{"price_cents": 1999}`. Decimal numbers can have rounding errors.
- Very large IDs as strings, because JavaScript loses precision above about 9 quadrillion.
- Pick one naming style (`due_date` or `dueDate`) and keep it.
- Know the difference between a field that is **missing** and one that is `null`.

### Converting

```python
import json
text = json.dumps({"done": False})     # dict -> string
data = json.loads(text)                # string -> dict
```

```js
const text = JSON.stringify({ done: false })
const data = JSON.parse(text)          // throws on bad JSON
```

Check a file from the terminal:

```bash
python -m json.tool data.json
```

## 8. Designing an API

Use nouns in paths and let the method be the verb.

| Action | Good | Avoid |
|---|---|---|
| List | `GET /api/tasks` | `/api/getTasks` |
| Create | `POST /api/tasks` | `/api/createTask` |
| Read one | `GET /api/tasks/7` | `/api/task?id=7` |
| Change | `PATCH /api/tasks/7` | `/api/updateTask` |
| Delete | `DELETE /api/tasks/7` | `GET /api/tasks/7/delete` |

Use one error shape everywhere:

```json
{ "error": "title is required", "field": "title" }
```

Never return everything at once from a big table. Use pages:

```text
GET /api/tasks?page=2&page_size=20
```

```json
{ "items": [], "page": 2, "page_size": 20, "total": 134 }
```

Old Android app versions stay installed on people's phones. Adding fields is usually safe if the client ignores unknown ones. Renaming or removing fields breaks old apps.

## 9. A complete Flask API

This keeps data in memory, so it is for learning only: data disappears on restart.

```bash
python -m venv .venv
source .venv/bin/activate
pip install flask
```

`app.py`:

```python
from flask import Flask, jsonify, request

app = Flask(__name__)
tasks = {}
next_id = 1


def error(message, status):
    return jsonify(error=message), status


@app.get("/api/tasks")
def list_tasks():
    return jsonify(list(tasks.values()))


@app.post("/api/tasks")
def create_task():
    global next_id
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return error("Body must be a JSON object", 400)
    title = data.get("title")
    if not isinstance(title, str) or not title.strip():
        return error("title is required", 422)
    task = {"id": next_id, "title": title.strip(), "done": False}
    tasks[next_id] = task
    next_id += 1
    return jsonify(task), 201


@app.get("/api/tasks/<int:task_id>")
def get_task(task_id):
    task = tasks.get(task_id)
    if task is None:
        return error("Task not found", 404)
    return jsonify(task)


@app.patch("/api/tasks/<int:task_id>")
def update_task(task_id):
    task = tasks.get(task_id)
    if task is None:
        return error("Task not found", 404)
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return error("Body must be a JSON object", 400)
    if "done" in data:
        if not isinstance(data["done"], bool):
            return error("done must be true or false", 422)
        task["done"] = data["done"]
    return jsonify(task)


@app.delete("/api/tasks/<int:task_id>")
def delete_task(task_id):
    if tasks.pop(task_id, None) is None:
        return error("Task not found", 404)
    return "", 204
```

```bash
flask run
```

There is no login here. [Guide 5](05-login-and-permissions.md) adds it.

## 10. The same ideas in Django

For real APIs, many Django projects use **Django REST Framework** (DRF). It handles validation, JSON and status codes for you. A plain read-only view looks like this:

```python
from django.http import JsonResponse
from django.views.decorators.http import require_GET

@require_GET
def health(request):
    return JsonResponse({"status": "ok"})
```

```python
# urls.py
from django.urls import path
from . import views

urlpatterns = [
    path("api/health/", views.health),
]
```

Django prefers a trailing slash. Be consistent: `/api/tasks` and `/api/tasks/` are different paths. Django can redirect a GET to add the slash, but it can't safely redirect a POST.

## 11. Calling the API from Vue

`fetch` does **not** throw on 404 or 500. Check `res.ok`.

```js
export async function api(path, { method = 'GET', body } = {}) {
  const res = await fetch(path, {
    method,
    headers: body ? { 'Content-Type': 'application/json' } : {},
    body: body ? JSON.stringify(body) : undefined,
  })
  if (res.status === 204) return null
  const data = await res.json().catch(() => null)
  if (!res.ok) {
    throw new Error(data?.error ?? `HTTP ${res.status}`)
  }
  return data
}
```

```vue
<script setup>
import { ref, onMounted } from 'vue'
import { api } from './api'

const tasks = ref([])
const loading = ref(true)
const error = ref('')

onMounted(async () => {
  try {
    tasks.value = await api('/api/tasks')
  } catch (e) {
    error.value = e.message
  } finally {
    loading.value = false
  }
})
</script>

<template>
  <p v-if="loading">Loading…</p>
  <p v-else-if="error">{{ error }}</p>
  <p v-else-if="tasks.length === 0">No tasks yet.</p>
  <ul v-else>
    <li v-for="task in tasks" :key="task.id">{{ task.title }}</li>
  </ul>
</template>
```

In development, let Vite forward API calls to the backend (`vite.config.js`):

```js
import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  plugins: [vue()],
  server: {
    proxy: { '/api': 'http://127.0.0.1:5000' },  // Django uses 8000
  },
})
```

## 12. Calling the API from Android

Retrofit is a widely used library. Add Retrofit, its kotlinx.serialization converter and the Kotlin serialization plugin, using their current versions.

```kotlin
import kotlinx.serialization.Serializable
import kotlinx.serialization.json.Json
import okhttp3.MediaType.Companion.toMediaType
import retrofit2.Response
import retrofit2.Retrofit
import retrofit2.converter.kotlinx.serialization.asConverterFactory
import retrofit2.http.Body
import retrofit2.http.GET
import retrofit2.http.POST

@Serializable
data class Task(val id: Int, val title: String, val done: Boolean)

@Serializable
data class NewTask(val title: String)

interface TaskApi {
    @GET("api/tasks")
    suspend fun list(): List<Task>

    @POST("api/tasks")
    suspend fun create(@Body task: NewTask): Response<Task>
}

private val json = Json { ignoreUnknownKeys = true }

val taskApi: TaskApi = Retrofit.Builder()
    .baseUrl("http://10.0.2.2:5000/")   // emulator -> your computer
    .addConverterFactory(json.asConverterFactory("application/json".toMediaType()))
    .build()
    .create(TaskApi::class.java)
```

Handle both kinds of failure:

```kotlin
viewModelScope.launch {
    try {
        val response = taskApi.create(NewTask("Buy milk"))
        if (response.isSuccessful) {
            val task = response.body()
            // update the screen state
        } else {
            // the server answered with an error: response.code()
        }
    } catch (e: IOException) {
        // no network, timeout, server unreachable
    } catch (e: SerializationException) {
        // the JSON did not match the data class
    }
}
```

A function that returns the data directly, like `list()`, throws `HttpException` on 4xx and 5xx. Catch it too.

Plain `http://` needs a network security config on Android (see `vibe-coder-handbook.md`, section 7).

## 13. Testing with curl and browser tools

```bash
curl -i http://127.0.0.1:5000/api/tasks

curl -i -X POST http://127.0.0.1:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{"title": "Buy milk"}'

curl -i -X PATCH http://127.0.0.1:5000/api/tasks/1 \
  -H "Content-Type: application/json" \
  -d '{"done": true}'

curl -i -X DELETE http://127.0.0.1:5000/api/tasks/1
```

- `-i` shows status and headers.
- `-v` shows the whole conversation.
- `-H` adds a header. `-d` sends a body.

**Browser:** press F12, open the Network tab, repeat the action and click the request. Read in this order: status, URL, method, request body, response body.

If curl works and your app fails, the server is probably fine. Compare the exact URL, headers and body.

## 14. CORS

An **origin** is scheme + host + port. `http://localhost:5173` and `http://localhost:5000` are different origins.

By default a browser page may not **read** responses from another origin. The server can allow it with CORS headers. For some requests the browser first sends an `OPTIONS` request, called a **preflight**.

Ways to solve a CORS error, best first:

1. Serve frontend and API from one address (Nginx in production, Vite proxy in development).
2. Allow only your own frontend's origin (`flask-cors` or `django-cors-headers`).
3. Allowing every origin is acceptable only for truly public data without login.

CORS is a browser rule. It does not protect your API from curl or from apps, and it is not a login system.

## 15. HTTPS, timeouts and retries

**HTTPS** encrypts the traffic and proves which server you reached. Use it for anything on the internet.

**Timeouts:** always assume the network can hang. Show the user a message and a retry button.

```js
const res = await fetch('/api/tasks', { signal: AbortSignal.timeout(10000) })
```

**Retries:** retry GET freely, with a growing delay (1s, 2s, 4s) and a limit. Be careful retrying POST, which can create duplicates.

## 16. Exercises

1. Run the Flask API and do all four curl commands.
2. Send broken JSON. Which status do you get?
3. Send `{"title": "   "}`. Which status and why?
4. Request task 999.
5. Add a `?done=true` filter to the list. Hint: `request.args.get("done")`.
6. Stop the server and see what your client shows.

**Answers:** (2) 400. (3) 422, because the JSON is fine but the value is not. (4) 404.

Filter solution:

```text
done = request.args.get("done")
items = list(tasks.values())
if done in ("true", "false"):
    items = [t for t in items if t["done"] == (done == "true")]
return jsonify(items)
```

## 17. Cheat sheet

```text
READ GET    CREATE POST    REPLACE PUT    CHANGE PATCH    REMOVE DELETE
200 ok  201 created  204 empty
400 bad request  401 who are you  403 not allowed  404 missing
405 wrong method  409 conflict  422 invalid  429 slow down
500 server bug  502 proxy can't reach app  503 unavailable  504 too slow
JSON: double quotes, no trailing commas, no comments, true/false/null
```

## Go deeper

- [HTTP API design checklist](../../backend/apis/http-api-design-checklist.md)
- [REST, GraphQL and gRPC](../../backend/apis/rest-graphql-and-grpc.md)
- [API Security Top 10](../../backend/security/api-security-top-10-2023-guide.md)
- [Vue setup and core dependencies](../../frontend/vue/vue-3-setup-and-core-dependencies.md)
- [Local DNS and intranet hosting](../../networking/local-dns-and-intranet-hosting/README.md)

Sources and checks: written as the draft of a beginner course and kept intact; the guide was re-read against the library's deeper material and linked rather than duplicated. The status-code list and header semantics were checked against RFC 9110 and the current MDN references; the Flask, DRF and Vite examples are the draft's, syntax-checked only. No server was started here. Source-only review: nothing in it was executed end to end on the target stack.
