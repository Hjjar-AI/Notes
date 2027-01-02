# Guide 5: Login and Permissions

[Programming foundations](README.md) · [Learning and research](../README.md)

Login code is where a small mistake can expose everyone's data. Use your framework's tools, and test the rules yourself.

## Contents

1. Two different questions
2. Storing passwords
3. Staying logged in
4. Cookies
5. CSRF and XSS
6. JWT in plain words
7. Django with a Vue frontend
8. Django REST Framework with Android
9. Flask
10. Android side
11. Roles and permissions
12. The most common hole
13. Other things a real app needs
14. Checklist and self-check

---

## 1. Two different questions

| Word | Question | Failure code |
|---|---|---|
| **Authentication** | Who are you? | 401 |
| **Authorization** | What may you do? | 403 (or 404 to hide that it exists) |

A logged-in user is not automatically allowed to do everything.

## 2. Storing passwords

Never store passwords as plain text. Never "encrypt" them so you can read them back. Store a **hash**: a one-way fingerprint.

- A **salt** is random data added to each password, so equal passwords get different hashes.
- Use a slow password algorithm: Argon2, scrypt, bcrypt or PBKDF2.
- Plain MD5 or SHA-256 are too fast and not suitable.

Django does this for you (`User.objects.create_user`). In Flask you can use Werkzeug:

```python
from werkzeug.security import generate_password_hash, check_password_hash

stored = generate_password_hash("correct horse battery")
print(check_password_hash(stored, "correct horse battery"))   # True
print(check_password_hash(stored, "wrong"))                   # False
```

## 3. Staying logged in

HTTP forgets. After login, the client must prove who it is on every request.

| | Session cookie | Token |
|---|---|---|
| How | Browser stores a cookie and sends it automatically | App stores a token and sends `Authorization: Bearer ...` |
| Where checked | Server looks up or verifies the session | Server looks up or verifies the token |
| Logout | Easy | Easy if tokens are stored on the server, harder with JWT |
| Main risk | CSRF | Theft of the stored token |
| Good for | Vue on the same site | Android and other apps |

A good default: **Django or Flask + Vue on the same address: session cookies. Android: tokens.**

## 4. Cookies

| Flag | Effect |
|---|---|
| `HttpOnly` | JavaScript can't read the cookie |
| `Secure` | Sent only over HTTPS |
| `SameSite=Lax` | Not sent on most requests started by other sites |
| `Max-Age` / `Expires` | How long it lives |

Session cookies should have the first three.

## 5. CSRF and XSS

**CSRF** (cross-site request forgery): you are logged in to your app. A bad website makes your browser send a request to it, and the browser attaches your cookie. Protection: a secret token that the bad site can't read, plus `SameSite`.

**XSS** (cross-site scripting): an attacker gets their JavaScript to run on your page. It can act as the user. Protection: let Vue and Django escape text, avoid `v-html` and `|safe` with user content.

Tokens in `localStorage` can be read by any script on the page, so XSS can steal them. That is one reason to prefer `HttpOnly` session cookies for web pages.

## 6. JWT in plain words

A JWT (JSON Web Token) has three parts: `header.payload.signature`.

- The payload is **readable by anyone**. It is encoded, not encrypted.
- The signature proves the server made it and nobody changed it.
- It needs a short expiry. A longer-lived **refresh token** gets new access tokens.
- Cancelling one before it expires needs extra work, such as a block list.

Never put passwords or private data in it. Always verify the signature and the expiry, with a library. For a small project, simple server-stored tokens or sessions are easier to get right than JWT.

## 7. Django with a Vue frontend (session login)

`views.py`:

```python
import json
from functools import wraps

from django.contrib.auth import authenticate, login, logout
from django.http import JsonResponse
from django.views.decorators.csrf import ensure_csrf_cookie
from django.views.decorators.http import require_GET, require_POST


def api_login_required(view):
    @wraps(view)
    def wrapper(request, *args, **kwargs):
        if not request.user.is_authenticated:
            return JsonResponse({"error": "Login required"}, status=401)
        return view(request, *args, **kwargs)
    return wrapper


@require_GET
@ensure_csrf_cookie
def csrf(request):
    return JsonResponse({"ok": True})


@require_POST
def login_view(request):
    try:
        data = json.loads(request.body)
        username, password = data["username"], data["password"]
    except (ValueError, KeyError, TypeError):
        return JsonResponse({"error": "username and password required"}, status=400)
    user = authenticate(request, username=username, password=password)
    if user is None:
        return JsonResponse({"error": "Wrong username or password"}, status=401)
    login(request, user)
    return JsonResponse({"username": user.username})


@require_POST
def logout_view(request):
    logout(request)
    return JsonResponse({"ok": True})


@require_GET
@api_login_required
def me(request):
    return JsonResponse({"username": request.user.username})
```

`urls.py`:

```python
from django.urls import path
from . import views

urlpatterns = [
    path("api/csrf", views.csrf),
    path("api/login", views.login_view),
    path("api/logout", views.logout_view),
    path("api/me", views.me),
]
```

Vue side:

```js
function getCookie(name) {
  return document.cookie
    .split('; ')
    .find((row) => row.startsWith(name + '='))
    ?.split('=')[1]
}

async function post(path, body) {
  return fetch(path, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'X-CSRFToken': getCookie('csrftoken'),   // read it fresh every time
    },
    body: JSON.stringify(body),
  })
}

export async function signIn(username, password) {
  await fetch('/api/csrf')
  const res = await post('/api/login', { username, password })
  if (!res.ok) throw new Error('Login failed')
}
```

Notes:

- Django changes the CSRF token at login, so don't save an old copy.
- With the Vite development proxy you may need `CSRF_TRUSTED_ORIGINS = ["http://localhost:5173"]` in your **development** settings.
- Don't add `@csrf_exempt` to "fix" a 403. Find out why the token is missing.

## 8. Django REST Framework with Android (tokens)

```bash
pip install djangorestframework
```

```python
# settings.py
INSTALLED_APPS = [
    # ...your existing apps...
    "rest_framework",
    "rest_framework.authtoken",
]

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.TokenAuthentication",
        "rest_framework.authentication.SessionAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticated",
    ],
}
```

```python
# urls.py
from django.urls import path
from rest_framework.authtoken.views import obtain_auth_token

urlpatterns = [path("api/token", obtain_auth_token)]
```

Run `python manage.py migrate`. The app posts `username` and `password`, receives `{"token": "..."}`, then sends:

```http
Authorization: Token 9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b
```

Note the word `Token` here, not `Bearer`. These basic tokens do not expire on their own. For expiry, use a maintained add-on library.

Return only the user's own objects:

```python
from rest_framework import serializers, viewsets
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = Task
        fields = ["id", "title", "done"]


class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer

    def get_queryset(self):
        return Task.objects.filter(owner=self.request.user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)
```

`fields` is an allow list. Avoid `"__all__"` on anything sensitive.

## 9. Flask (session login, small complete example)

```python
import os
from functools import wraps

from flask import Flask, jsonify, request, session
from werkzeug.security import check_password_hash, generate_password_hash

app = Flask(__name__)
app.config.update(
    SECRET_KEY=os.environ["SECRET_KEY"],
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=os.environ.get("COOKIE_SECURE", "1") == "1",
)

# Demo data. A real app uses a database.
USERS = {
    "ana": {"id": 1, "hash": generate_password_hash("ana-demo-password")},
    "omar": {"id": 2, "hash": generate_password_hash("omar-demo-password")},
}
TASKS = {10: {"id": 10, "owner": 1, "title": "Ana's private task"}}


def login_required(view):
    @wraps(view)
    def wrapper(*args, **kwargs):
        if "user_id" not in session:
            return jsonify(error="Login required"), 401
        return view(*args, **kwargs)
    return wrapper


@app.post("/api/login")
def login():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="Bad request"), 400
    user = USERS.get(str(data.get("username", "")))
    if not user or not check_password_hash(user["hash"], str(data.get("password", ""))):
        return jsonify(error="Wrong username or password"), 401
    session.clear()
    session["user_id"] = user["id"]
    return jsonify(ok=True)


@app.post("/api/logout")
def logout():
    session.clear()
    return jsonify(ok=True)


@app.get("/api/tasks/<int:task_id>")
@login_required
def get_task(task_id):
    task = TASKS.get(task_id)
    if task is None or task["owner"] != session["user_id"]:
        return jsonify(error="Not found"), 404
    return jsonify(task)
```

To try it over plain HTTP on your own computer:

```bash
python -c "import secrets; print(secrets.token_hex(32))"   # make a key
export SECRET_KEY=paste-the-key-here
export COOKIE_SECURE=0
flask run
```

```bash
curl -c jar.txt -H "Content-Type: application/json" \
  -d '{"username":"omar","password":"omar-demo-password"}' \
  http://127.0.0.1:5000/api/login

curl -i -b jar.txt http://127.0.0.1:5000/api/tasks/10     # 404: not Omar's
```

Important:

- Flask's default session cookie is **signed, not encrypted**. The user can read it. Don't put secrets in it.
- Flask has no built-in CSRF protection. With cookie logins, add `CSRFProtect` from Flask-WTF. `SameSite=Lax` alone is only partial protection.
- For bigger apps, use Flask-Login rather than growing your own.

## 10. Android side

Add the token to every request with an OkHttp interceptor:

```kotlin
class AuthInterceptor(private val tokenProvider: () -> String?) : Interceptor {
    override fun intercept(chain: Interceptor.Chain): Response {
        val token = tokenProvider() ?: return chain.proceed(chain.request())
        val request = chain.request().newBuilder()
            .header("Authorization", "Token $token")   // or "Bearer $token"
            .build()
        return chain.proceed(request)
    }
}
```

Use this client only for your own API, so the token is never sent to another host.

Storing the token:

- `EncryptedSharedPreferences` and the rest of `androidx.security:security-crypto` are **deprecated**. AI tools may still suggest them.
- Keep it in app-private storage (DataStore or SharedPreferences). For sensitive apps, encrypt it first with a key from the **Android Keystore**.
- Exclude it from backups.
- Never write it to logs. Delete it on logout.
- When the server answers 401, send the user to the login screen.

## 11. Roles and permissions

Typical roles: visitor, user, staff, admin.

Django has permissions for each model (add, change, delete, view) and **groups** that collect them.

```python
from django.contrib.auth.decorators import login_required, permission_required


@login_required
@permission_required("tasks.delete_task", raise_exception=True)
def delete_any_task(request, task_id):
    ...
```

Replace `tasks` with your app's name.

Rules:

- **Deny by default.** Open only what needs to be open.
- Decide roles on the server. Never accept `"is_admin": true` from a client.
- Hiding a button is good design, not security. Anyone can call the API directly.
- Don't let clients set fields such as `owner`, `role` or `balance`.

## 12. The most common hole

Changing an ID in the URL shows someone else's data:

```text
GET /api/invoices/1001    <- mine
GET /api/invoices/1002    <- someone else's, and the server returns it
```

Fix it in the query:

```text
# wrong
Task.objects.get(pk=task_id)

# right
get_object_or_404(Task, pk=task_id, owner=request.user)
```

**Test it:** make two accounts. With account B, try to read, edit and delete account A's items. Also try every endpoint while logged out. Do this after every big AI change.

## 13. Other things a real app needs

- **Rate limiting** on login and password reset (for example `django-axes` or `Flask-Limiter`).
- **Same message** for unknown user and wrong password, so attackers can't find accounts.
- **Password reset** links that are random, short-lived and single use. Use the framework's tool.
- **Password rules**: favour length, allow password managers, block very common passwords.
- **Two-factor login** for admin accounts.
- **"Sign in with Google" and similar**: use a maintained library, never write the flow yourself.
- **Change the default admin habits**: strong password, HTTPS only.
- **Account deletion**: let users remove their account and data.

## 14. Checklist and self-check

- [ ] Passwords are hashed by a trusted library
- [ ] Every private endpoint checks login on the server
- [ ] Every object is filtered by owner or permission
- [ ] Two-account test passed
- [ ] Cookies are `HttpOnly`, `Secure`, `SameSite`
- [ ] CSRF protection is on for cookie logins
- [ ] Login attempts are limited
- [ ] HTTPS everywhere that carries a password or token
- [ ] No secrets in Git, logs, the APK or the Vue build

**Questions**

1. Difference between 401 and 403?
2. Can a user read the contents of a JWT?
3. Is hiding the "Delete" button enough?
4. Where is the ownership check done?

**Answers:** (1) Not identified, versus identified but not allowed. (2) Yes. (3) No. (4) On the server.

## Go deeper

- [Sessions, permissions and private storage](../../backend/security/sessions-permissions-and-private-storage.md)
- [OWASP Top 10 2025](../../backend/security/owasp-top-10-2025-guide.md)
- [ASVS 5.0.0](../../backend/security/asvs-5.0.0-guide.md)
- [Real-time Django, Vue and Android](../../backend/apis/real-time-django-vue-and-android.md)
- [Security audit review](../../agent-workflows/prompts/security-and-compliance/security-audit-review.md)

Sources and checks: written as the draft of a beginner course and kept intact; the guide was re-read against the library's deeper material and linked rather than duplicated. Password-hashing and session guidance was checked against Django's authentication documentation, the OWASP Password Storage and Session Management cheat sheets, and the current DRF token documentation. No login flow was implemented or tested here. Source-only review: nothing in it was executed end to end on the target stack.
