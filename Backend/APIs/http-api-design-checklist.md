# HTTP API design checklist

A practical checklist for REST-style JSON APIs consumed by web and mobile clients. Choose the style first in [REST, GraphQL, and gRPC](REST%2C%20GraphQL%2C%20and%20gRPC.md). For clients that may lose connectivity or retry a write, also read [Write recovery and uncertain outcomes](../../Verification%20and%20Recovery/durable-writes-and-offline-recovery.md#source-versioned-writes-and-uncertain-outcomes).

- [Resources and methods](#resources-and-methods)
- [Status codes](#status-codes)
- [Errors](#errors)
- [Pagination, filtering and sorting](#pagination-filtering-and-sorting)
- [Idempotency and concurrency](#idempotency-and-concurrency)
- [Versioning and compatibility](#versioning-and-compatibility)
- [Security](#security)
- [Documentation and testing](#documentation-and-testing)

## Resources and methods

Name collections with plural nouns and let the HTTP method carry the action.

| Operation | Request | Success |
| --- | --- | --- |
| List | `GET /patients` | `200` with a page of items |
| Read | `GET /patients/42` | `200` |
| Create | `POST /patients` | `201` with a `Location` header |
| Replace | `PUT /patients/42` | `200` or `204` |
| Partial update | `PATCH /patients/42` | `200` |
| Delete | `DELETE /patients/42` | `204` |
| Action that is not CRUD | `POST /orders/42/cancel` | `200` or `202` |

`GET` must not change state and should be safe to repeat. Nest only one level (`/patients/42/visits`) and expose deeper resources under their own paths.

## Status codes

| Code | Use it when |
| --- | --- |
| `200` OK | Successful read or update that returns a body |
| `201` Created | A resource was created |
| `202` Accepted | Work was queued and is not finished |
| `204` No Content | Success with nothing to return |
| `400` Bad Request | Malformed request |
| `401` Unauthorized | Not authenticated, or the credential is invalid |
| `403` Forbidden | Authenticated but not allowed |
| `404` Not Found | Resource does not exist, or you do not want to reveal that it does |
| `409` Conflict | State conflict, such as a duplicate or a stale version |
| `412` Precondition Failed | An `If-Match` precondition did not hold |
| `422` Unprocessable Content | Well-formed but fails validation |
| `429` Too Many Requests | Rate limit hit; include `Retry-After` |
| `500` / `503` | Server fault / temporarily unavailable |

Do not return `200` with an error inside the body. Clients and monitoring tools rely on the status code.

## Errors

Use one error shape everywhere. Example, loosely following RFC 9457 problem details:

```json
{
  "type": "validation_error",
  "title": "Invalid request",
  "status": 422,
  "detail": "One or more fields are invalid.",
  "request_id": "9f3c0c1e",
  "errors": [
    { "field": "birth_date", "message": "Must be a date in the past." }
  ]
}
```

Make messages useful to developers without leaking internals: no stack traces, SQL, file paths or whether a username exists. Include a request ID that also appears in server logs. See [Logging and monitoring basics](../../Operations/logging-and-monitoring-basics.md).

## Pagination, filtering and sorting

- Always paginate collections and set a maximum page size.
- Prefer **cursor pagination** for large or changing data. Offset pages skip or repeat rows when data changes between requests.
- Filters as query parameters: `GET /visits?status=open&from=2026-01-01`.
- Sorting: `?sort=-created_at` for descending.
- Return enough to continue: a `next` cursor or link, and a total only if it is cheap to compute.

```json
{
  "items": [ { "id": 101 }, { "id": 102 } ],
  "next_cursor": "eyJpZCI6IDEwMn0"
}
```

## Idempotency and concurrency

| Problem | Technique |
| --- | --- |
| A client retries a `POST` after a timeout and creates a duplicate | Accept an `Idempotency-Key` header and return the stored result for a repeated key |
| Two users edit the same record | Return an `ETag` (or a version field). Require `If-Match` on updates and answer `412` or `409` when stale. |
| Network drops after the server committed | The client must be able to look the result up again by a stable identifier |

`PUT` and `DELETE` are idempotent by definition, which makes them safe to retry. `POST` and often `PATCH` are not, unless you design them to be.

## Versioning and compatibility

- Adding an optional field or a new endpoint is compatible. Removing or renaming a field, changing a type, or tightening validation is not.
- Version in the path (`/v1/`) or a header, and keep the old version running until every client has moved. Mobile apps may stay on old versions for months.
- Clients should ignore unknown fields so the server can add them.
- Roll out in order: server accepts both shapes, clients switch, then the server drops the old shape. See [Client-server rollout](../../Operations/client-server-rollout.md).
- Use ISO 8601 for timestamps and send them in UTC with an offset.

## Security

- Authenticate every non-public endpoint, then check **authorization per object**, not just per endpoint. See [Sessions, permissions and private storage](../Security/Sessions%20Permissions%20and%20Private%20Storage.md).
- Validate input type, length and range on the server regardless of client checks.
- Return only fields the caller is entitled to see; do not serialize whole database rows.
- Rate-limit authentication and expensive endpoints.
- Use HTTPS only. Configure CORS to the specific origins you need, not `*`, when credentials are involved. CSRF and cookie settings for single-page apps are in [Web security for Django hosts](../Security/Web%20Security%20-%20Django%20Hosts%2C%20CSRF%2C%20and%20SPA%20Cookies.md).
- Never put secrets or personal identifiers in URLs, because URLs are logged by proxies and browsers.

## Documentation and testing

- Publish an OpenAPI description and generate examples from tests, so documentation cannot drift.
- Test the failure paths: invalid input, missing authentication, wrong user, duplicate request, stale version.
- Add contract tests where a mobile client depends on the exact shape. See [Testing Django and Flask with pytest](../testing-django-and-flask-with-pytest.md).

[APIs index](README.md) · [Backend index](../README.md)
