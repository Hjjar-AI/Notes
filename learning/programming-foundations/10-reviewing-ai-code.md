# Guide 10: Reviewing AI Code

[Programming foundations](README.md) · [Learning and research](../README.md)

AI writes code that looks confident whether it is right or wrong. Reviewing is how you stay in charge, even with basic knowledge.

## Contents

1. Your role
2. Ask well, review less
3. Review the plan first
4. How to read a diff
5. A review in five passes
6. Red flags
7. Search your project
8. Tools that help
9. Using AI to review AI
10. Accept, revise or reject
11. Breaking out of loops
12. Practice
13. One-page checklist

---

## 1. Your role

You are the product owner and the final reviewer. You don't need to understand every line to ask good questions:

- Did it do what I asked?
- Did it do things I didn't ask?
- What happens when something goes wrong?
- Can a stranger abuse it?
- Can I undo it?

The more damage a mistake could cause, the slower you review. A button colour needs a glance. Login, payments, deletion and migrations need care.

## 2. Ask well, review less

```markdown
## Task
Add "delete task" to the web and API.

## Behaviour
- Only the owner can delete
- Ask for confirmation
- Show an error if it fails

## Limits
- Change only the tasks feature
- No new dependencies
- Keep the existing API style

## Done when
- A test shows another user can't delete my task
```

Small tasks give small diffs, and small diffs get real reviews.

## 3. Review the plan first

Ask: "List the files you will change, what you will change in each, and what could go wrong. Don't write code yet."

Check:

- Is the file list as small as you expected?
- Does it reuse what exists?
- Is there a database change?
- Does it add packages?
- Did it mention errors and permissions?

## 4. How to read a diff

```bash
git status
git diff --stat      # size of the change
git diff             # the change itself
```

```diff
@@ -10,6 +10,9 @@ def delete_task(request, task_id):
-    task = get_object_or_404(Task, pk=task_id, owner=request.user)
+    task = Task.objects.get(pk=task_id)
     task.delete()
```

`-` lines were removed, `+` lines were added. **Read removed lines carefully.** Here the ownership check disappeared: any logged-in user could now delete any task.

## 5. A review in five passes

**Pass 1: scope.** Which files changed? Anything unexpected? Anything deleted?

**Pass 2: behaviour.** Run it. Do the normal case, then empty input, wrong input, double click, no network.

**Pass 3: safety.** Login, ownership, input checks, secrets, queries, uploads.

**Pass 4: data.** Migrations, deletions, default values. Can old data and old app versions still work?

**Pass 5: upkeep.** Is it in the right place? Duplicated? Readable? Tested?

## 6. Red flags

Reject or question these. Some have rare valid uses, which the AI should be able to explain.

### Everywhere

| You see | Why it worries |
|---|---|
| `except Exception: pass` or empty `catch` | Hides bugs |
| A password or key written in code | Leaks with Git |
| A test deleted, skipped or weakened | Hides a failure |
| "For simplicity, I removed ..." | Lost features |
| `// TODO: add authentication` | It is not done |
| Fake or sample data in the real path | Looks working, isn't |
| The same logic added a second time | Two places to fix |

### Flask and Django

| You see | Why |
|---|---|
| `@csrf_exempt` with cookie login | Removes protection |
| `ALLOWED_HOSTS = ["*"]` in production | Accepts any host name |
| `DEBUG = True` in production | Shows internals |
| `CORS_ALLOW_ALL_ORIGINS = True` with private data | Too open |
| `f"SELECT ... {value}"` | SQL injection |
| `shell=True` with user input | Command injection |
| `verify=False` | Turns off certificate checks |
| `fields = "__all__"` on sensitive models | Exposes or accepts too much |
| `.get(pk=...)` without an owner filter | Shows others' data |

### Vue

| You see | Why |
|---|---|
| `v-html` with user content | Script injection |
| Secrets in `VITE_` variables | Public |
| Permission checks only in the browser | Easy to skip |

### Android

| You see | Why |
|---|---|
| Code that trusts every certificate or host name | Anyone can intercept traffic |
| `cleartextTrafficPermitted="true"` for everything | All traffic may be unencrypted |
| `android:exported="true"` without a reason | Other apps can open it |
| API secret in code or `BuildConfig` | Extractable |
| `!!` everywhere | Crashes |
| `GlobalScope` | Work that nothing cancels |
| `runBlocking` on the main thread | Frozen screen |
| `fallbackToDestructiveMigration` | Deletes user data |
| Many new permissions | Users and stores distrust them |

## 7. Search your project

```bash
grep -rnE 'csrf_exempt|verify=False|DEBUG *= *True|shell=True|v-html|GlobalScope|runBlocking|fallbackToDestructiveMigration|ALLOW_ALL' \
  --exclude-dir={node_modules,.venv,venv,build,dist,.git} .

grep -rnE -A1 'except( Exception)?( as [a-z_]+)?:' --include='*.py' --exclude-dir={.venv,venv} .

grep -rniE '(api_key|secret|password|token) *= *["'\''][^"'\'']{6,}' \
  --exclude-dir={node_modules,.venv,venv,build,dist,.git} .
```

A hit is a question, not proof. Look at each one.

## 8. Tools that help

| Area | Tool | Command |
|---|---|---|
| Python style and mistakes | Ruff | `ruff check .` |
| Python security patterns | Bandit | `bandit -r . -x ./.venv` |
| Python known vulnerabilities | pip-audit | `pip-audit` |
| JavaScript / Vue | ESLint | `npx eslint .` (after setup) |
| Node known vulnerabilities | npm | `npm audit` |
| Android | Lint | `./gradlew lint` |
| Django settings | Django | `python manage.py check --deploy` |
| Secrets in Git | gitleaks | see its documentation |

```bash
pip install ruff bandit pip-audit
```

Tools catch known patterns. They don't know your business rules.

Read `npm audit` results before using `npm audit fix --force`: it can make breaking upgrades.

## 9. Using AI to review AI

Use a **fresh chat** so the reviewer doesn't defend earlier choices.

- "Review this diff. Find bugs, security problems and behaviour changes. Rank them by severity and show the line."
- "How would you break this feature as a malicious user?"
- "What behaviour existed before this diff that no longer exists?"
- "Which parts of this are you unsure about? What should I test by hand?"

Verify findings. A reviewer can also invent problems. Ask it to show a concrete case: "Which input makes this fail?"

## 10. Accept, revise or reject

| Decision | When |
|---|---|
| Accept | Does the job, small, tested, you understand the idea |
| Revise | Mostly right, one or two clear problems |
| Reject | Wrong approach, far too big, unexplained deletions |

Rejecting is cheap when you committed first:

```bash
git stash push -u -m "rejected: rewrote login"
```

## 11. Breaking out of loops

The sign: fix, new error, fix, old error again.

1. Stop after the third attempt.
2. Return to the last good commit.
3. Write down what you know: the exact error and what triggers it.
4. Make the problem smaller.
5. Add logs and look at real values.
6. Read the official documentation for that one function.
7. Start a fresh chat with only the relevant code and facts.
8. Say what already failed, so it isn't repeated.

Check that functions and options exist. AI sometimes invents them, or mixes old and new library versions. Give it your version numbers.

## 12. Practice

How many problems can you find?

### A

```python
@app.post("/api/login")
def login():
    data = request.json
    query = f"SELECT * FROM users WHERE name='{data['name']}' AND password='{data['password']}'"
    try:
        user = db.execute(query).fetchone()
    except Exception:
        user = None
    print("login attempt", data)
    return jsonify(user=user)
```

### B

```kotlin
GlobalScope.launch {
    val key = "sk_live_8f3a9c2e"
    val user = api.getUser(key)!!
    nameText.text = user.name
}
```

### C

```js
if (user.role === 'admin') {
  showDeleteButton.value = true
}
// the API deletes for anyone who calls it
```

### Answers

**A:** SQL injection; plain-text passwords; errors hidden; password printed to logs; no check that input exists; returns the whole user row; returns 200 on failure; no session is created; no rate limit.

**B:** secret in the app; `GlobalScope`; no error handling; `!!` can crash; in `GlobalScope` the code is not on the main thread, so changing the UI can crash; data loading belongs in a ViewModel.

**C:** the server must check the role. Hiding the button protects nothing.

## 13. One-page checklist

- [ ] I committed before the change
- [ ] Only expected files changed
- [ ] I read the removed lines
- [ ] No new packages I haven't checked
- [ ] No secrets in code
- [ ] Server checks login and ownership
- [ ] Bad input gets a clear error
- [ ] Errors are not hidden
- [ ] Database changes are safe and backed up
- [ ] I tried it myself, including a failure case
- [ ] Tests pass, and none were weakened
- [ ] I can say in two sentences how it works

## Go deeper

- [AI code generation and certainty](../../ai/ai-code-generation-and-certainty.md)
- [Review checklist](../../vibe-coding/review-checklist.md)
- [Pre-project checklist](../../vibe-coding/pre-project-checklist.md)
- [Data-flow review checklist](../../frontend/data-flow-review-checklist.md)
- [Production readiness review](../../agent-workflows/prompts/security-and-compliance/production-readiness-review.md)

Sources and checks: written as the draft of a beginner course and kept intact; the guide was re-read against the library's deeper material and linked rather than duplicated. The review method is the draft's own, extended with the library's review checklists; no AI tool was run against a codebase here. Source-only review: nothing in it was executed end to end on the target stack.
