# Checklist: predictable data flow in a single-page app

Findings that recur in a store-based frontend. The Vue and Pinia names are examples from a review of Quiz (Mukhtabir).

[Frontend](README.md)

| Look for | Fix direction |
| --- | --- |
| Stores with an `error` field but no `clearError()`, and views writing `store.error = null` | Give the store the action and use it |
| A cache kept in a composable beside the store | One owner for each piece of server data |
| List fetches that can finish out of order, such as fast filter changes | Cancel or ignore stale requests in the API client, list controller and filter bar |
| Similar report cards or stat tiles built separately | Reuse the base empty-state and tile components |
| The active navigation section computed in both desktop and mobile navigation | One shared route registry |
| A special runner (e.g., a timed exam) reimplementing navigation and answering | Reuse the shared question controller |
| One large service with many unrelated consumers | Split it by domain; leave cohesive services alone |
| Feature code under global `components` or `composables` | Move it into its feature folder |

Search for every consumer before moving or splitting anything, and treat a list like this as candidates until checked against the current code.

*Generalized from a saved review dated 11 October 2026; not re-checked.*
