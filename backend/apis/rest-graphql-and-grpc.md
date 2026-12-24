---
title: REST, GraphQL, and gRPC
updated: 2026-10-11 15:28:12Z
created: 2026-10-11 14:46:34Z
---

# REST, GraphQL, and gRPC

## Contents

- [Part 1: The Genesis (Why do we have three?)](#note-section-1)
- [Part 2: The Wire-Level Mechanics (How bytes actually travel)](#note-section-2)
- [Part 3: The Request-Response Lifecycle & Error Handling](#note-section-3)
- [Part 4: Performance & Scalability (The Hidden Costs)](#note-section-4)
- [Part 5: Developer Experience (DX), Tooling, and Debugging](#note-section-5)
- [Part 6: Security & Attack Vectors](#note-section-6)
- [Part 7: Caching Strategies (The Silent Performance Killer)](#note-section-7)
- [Part 8: File Uploads & Binary Data](#note-section-8)
- [Part 9: The Network Environment Matters (Critical Decision Filter)](#note-section-9)
- [Part 10: The Ultimate Decision Framework (Exhaustive)](#note-section-10)
- [Part 11: Real-World Hybrid Architectures (The Status Quo in Big Tech)](#note-section-11)
- [Part 12: Operational Overhead & Observability](#note-section-12)
- [Final Verdict (The "Tiny Detail" Closure)](#note-section-13)


This is the **definitive, exhaustive guide** to REST, GraphQL, and gRPC. Based on our previous breakdown, we are now expanding into every crevice—historical context, wire-level mechanics, error handling, security pitfalls, versioning strategies, hidden operational costs, and real-world hybrid architectures. 

If you are an architect, senior developer, or platform engineer, this is your cheat sheet for the next 5 years.

---

<a id="note-section-1"></a>

### Part 1: The Genesis (Why do we have three?)

- **REST (2000 - Roy Fielding)**: Born from PhD research on the Web's architectural style. It solved the chaos of SOAP by leveraging the existing HTTP spec. The core revelation was *statelessness* and *uniform interfaces*—treating everything as a manipulable resource.
- **GraphQL (2012 - Facebook/Meta)**: Built to solve the Facebook mobile newsfeed. REST required multiple round-trips (fetch friends, fetch their posts, fetch photos). Mobile networks are slow and unreliable. They needed a language where the client declares exactly what it needs in *one* request to a single endpoint.
- **gRPC (2015 - Google)**: Born from Google's internal "Stubby" RPC system. Google handles billions of internal microservice calls daily. JSON was too slow to parse and too large to transmit. They needed a binary protocol with strict contracts to enable auto-scaling and polyglot (multi-language) microservices without HTTP/1.1 head-of-line blocking.

---

<a id="note-section-2"></a>

### Part 2: The Wire-Level Mechanics (How bytes actually travel)

**REST (HTTP/1.1 & HTTP/2)**
- **Transport**: Uses standard TCP. Typically HTTP/1.1 with `Keep-Alive` headers. 
- **Headers**: Heavy plain-text headers (often 800+ bytes per request) that are repeated on every call.
- **Payload**: Plain-text JSON or XML. JSON is parsed via `JSON.parse()` which scans the entire string sequentially—CPU intensive at scale.
- **Multipart**: Natively supports `multipart/form-data` for file uploads via boundary strings.

**GraphQL (HTTP/1.1 & HTTP/2)**
- **Transport**: Sends all requests as a `POST` to a single endpoint (`/graphql`). The query is a string inside the JSON body (`{"query": "...", "variables": {...}}`).
- **Headers**: Same plain-text HTTP headers as REST. 
- **Payload**: Returns JSON. However, because the client selects fields, the *shape* of the JSON varies wildly per request, making server-side JSON serialization optimization harder (caching the serialized string is nearly impossible).

**gRPC (HTTP/2 ONLY)**
- **Transport**: **Crucial distinction**: It runs *exclusively* on HTTP/2. This means it uses a single persistent TCP connection with multiplexed streams.
- **Headers**: HTTP/2 compresses headers using HPACK, drastically reducing overhead for repeated headers.
- **Payload**: **Protobuf (Protocol Buffers)** binary format. It is a tagged union—meaning fields are identified by numbers (e.g., `field_number = 1`) rather than strings (`"user_id"`). This results in payloads that are **3x to 10x smaller** than JSON and serialization/deserialization is near-instantaneous because it maps directly to C-like structs in memory.
- **Framing**: Uses *length-prefixed framing* (message length + message data) instead of chunked transfer, making it easier for parsers to split streams.

---

<a id="note-section-3"></a>

### Part 3: The Request-Response Lifecycle & Error Handling

**Status Codes:**
- **REST**: Relies entirely on HTTP status codes. `200 OK` (success), `201 Created`, `400 Bad Request` (client error), `401 Unauthorized`, `403 Forbidden`, `404 Not Found`, `500 Internal Server Error`. Caches and proxies understand these natively.
- **GraphQL**: **Major trap.** GraphQL always returns a **`200 OK`** HTTP status code—even if the query fails! Why? Because the server *processed* the request successfully, but the *business logic* failed. Errors are returned inside the response body: `{"data": null, "errors": [{"message": "..."}]}`. 
  - *Partial success*: If you request 3 fields and 1 fails, GraphQL returns a `200` with partial `data` for the successful fields and an `errors` array for the failed one. You must parse the `errors` array in your client code.
- **gRPC**: Uses a fixed set of **gRPC Status Codes** (small binary integers). e.g., `0 = OK`, `2 = UNKNOWN`, `5 = NOT_FOUND`, `6 = ALREADY_EXISTS`, `13 = INTERNAL`, `4 = DEADLINE_EXCEEDED`. These are sent in the HTTP/2 *Trailers* (not headers), which means intermediate HTTP proxies sometimes strip them out—breaking debugging.

**Idempotency:**
- **REST**: Natively defined by HTTP verbs. `GET`, `PUT`, `DELETE`, `HEAD`, `OPTIONS` are idempotent (can be retried safely). `POST` is **not** idempotent (submitting an order twice creates two orders).
- **GraphQL**: `query` (read) is idempotent. `mutation` (write) is **not automatically idempotent**. You must implement idempotency keys (`idempotency_key` header) client-side to prevent double submissions.
- **gRPC**: No built-in method-level idempotency. You must define it in your `.proto` file using `option idempotency_level = IDEMPOTENT;` or `NO_SIDE_EFFECTS`. The gateway/interceptor must handle retries manually.

---

<a id="note-section-4"></a>

### Part 4: Performance & Scalability (The Hidden Costs)

**Over-fetching / Under-fetching (Bandwidth):**
- **REST**: Fails here. `/user/123` returns 50 fields; the mobile UI only needs 3 fields. Wasteful over cellular networks.
- **GraphQL**: Wins here. Fetches *only* the requested fields. Saves massive bandwidth on mobile.
- **gRPC**: Protobuf binary saves bandwidth here too, but the client receives the *entire* proto message unless you use `FieldMask` partial responses (which adds complexity).

**Server CPU Utilization:**
- **REST**: `JSON.parse()` is expensive. A single `200 OK` large JSON blob can spike CPU usage on high-traffic gateways (e.g., Node.js/Express).
- **GraphQL**: **Worst for CPU.** The server must parse the query, validate it against the schema, execute *resolvers* (which may be async), and then assemble the nested JSON. The `N+1` problem (a query that asks for 100 friends, each requiring a separate DB call) is the top cause of production outages. Requires middleware like `dataloader` (batching + caching) to survive.
- **gRPC**: **Best for CPU.** Protobuf maps directly to native memory structures. Parsing is O(n) with zero-allocation parsing in many languages (C++/Rust/Go). 

**Streaming (Real-time):**
- **REST**: No native streaming. You must hack it using WebSockets (for live data) or Server-Sent Events (SSE), which are separate protocols.
- **GraphQL**: Supports **Subscriptions** over WebSockets, but maintaining the WebSocket connection state on the server is memory-intensive. Also supports *Defer/Stream* (experimental) for partial responses.
- **gRPC**: **The undisputed king.** Offers 4 types of streaming: 
  1. Unary (request-response)
  2. Server-streaming (client requests, server pushes a stream back)
  3. Client-streaming (client pushes a stream, server responds once)
  4. **Bidirectional streaming** (both sides send a stream concurrently, ideal for chat, live dashboards, and real-time game state sync).

---

<a id="note-section-5"></a>

### Part 5: Developer Experience (DX), Tooling, and Debugging

**Human Readability:**
- **REST**: Excellent. You can paste the URL into a browser or use `curl`. Responses are pretty-printable JSON.
- **GraphQL**: Excellent. **Introspection** means you can query the schema itself: `{ __schema { types { name } } }`. Tools like GraphiQL and Apollo Studio provide auto-complete, documentation, and query cost-analysis built-in.
- **gRPC**: **Abysmal.** The wire is binary. To debug, you need specialized tools like `grpcurl`, `evans`, or enable server reflection. You must know the exact `.proto` file to decode the bytes. This raises the learning curve for new developers significantly.

**Code Generation (Type Safety):**
- **REST**: Requires third-party tools like **OpenAPI/Swagger**. You write a `yaml` spec, then generate client SDKs. Maintaining the spec vs the actual code often drifts.
- **GraphQL**: Uses **GraphQL Code Generator**. Since the schema is already typed, you can generate TypeScript, C#, or Swift types directly from the schema and your queries. This provides end-to-end type safety with zero drift.
- **gRPC**: **The gold standard.** The `.proto` file is the *single source of truth*. Using `protoc`, you generate server skeletons (interfaces) and client stubs in **12+ languages** instantly. If the proto changes, the build fails. No runtime guessing.

**Versioning & Contract Evolution:**
- **REST**: The standard approach is **URI Versioning** (`/api/v1/users` -> `/api/v2/users`). This leads to code duplication, legacy code rot, and massive long-term maintenance headaches. Alternatively, use header versioning (`Accept-Version: 2`), which is cleaner but rarely used.
- **GraphQL**: **Evolutionary (non-breaking).** You *never* version the endpoint. Instead, you use the **`@deprecated`** directive. You add new fields, mark old ones as deprecated, and remove them only after monitoring telemetry to ensure no clients use them anymore. This encourages continuous deployment without branching codebases.
- **gRPC**: **Backward and Forward compatible** (if you follow rules). 
  - *Rule 1*: Never change the `field number` (e.g., `string name = 1;` must stay `1`). 
  - *Rule 2*: Never change the data type of a field.
  - *Rule 3*: Use `reserved` keyword to prevent reuse of deleted field numbers.
  - Adding a new field is *non-breaking* (old clients ignore it; new clients set defaults). This allows microservices to update independently.

---

<a id="note-section-6"></a>

### Part 6: Security & Attack Vectors

**Authentication / Authorization:**
- **REST**: Standard `Authorization: Bearer <JWT>` or Basic Auth. Proxies and CDNs can inspect the `Authorization` header to route or block requests.
- **GraphQL**: Same `Bearer` token standard, but you must implement it inside **Context** (which passes to all resolvers). The challenge is *field-level authorization*—different fields require different permissions, which bloats resolver logic.
- **gRPC**: Primarily uses **mTLS (Mutual TLS)** for service-to-service identity in zero-trust networks. Additionally, supports token-based via interceptors. Because headers are compressed, token sniffing is slightly harder.

**Primary Attack Vectors:**
- **REST**: **DDoS/API Abuse**. Standard rate-limiting per IP/API key is straightforward because endpoints are distinct.
- **GraphQL**: **The Billion-Query Attack**. A malicious actor can craft a deeply nested recursive query (e.g., `user { friends { friends { ... } } }`) that uses exponential CPU. **Mandatory mitigations**:
  - Query Depth Limiting (max depth = 5).
  - Query Complexity Analysis (cost per field, stop at 1000 points).
  - Persistent Queries (allow only pre-approved hashed queries).
  - Timeout middlewares.
- **gRPC**: **Streaming Exhaustion**. A malicious client can open thousands of server-streaming requests and never consume the data, causing memory leaks on the server. Mitigation requires HTTP/2 stream limits and `grpc-max-concurrent-streams` configuration.

---

<a id="note-section-7"></a>

### Part 7: Caching Strategies (The Silent Performance Killer)

- **REST**: **Native HTTP Caching.** Uses `ETag` (entity tags) and `Cache-Control` headers (max-age, s-maxage). CDNs (like Cloudflare/Akamai) cache REST responses aggressively without touching your origin server. This is why REST remains unbeatable for public static content.
- **GraphQL**: **Notoriously difficult.** Since all requests hit `POST /graphql`, CDNs don't cache them. Client-side caching requires **Normalized Caching** (Apollo Client default) which breaks the cache into pieces using `__typename` and `id`. If you need CDN caching, you must adopt *Persisted Queries* with `GET` requests (using query hashes as the URL), but this adds heavy infrastructure overhead.
- **gRPC**: **Virtually no HTTP caching.** RPC calls are treated as dynamic operations. Caching must happen at the application level via distributed caches (Redis/Memcached) baked directly into the service logic.

---

<a id="note-section-8"></a>

### Part 8: File Uploads & Binary Data

- **REST**: **Native and easy.** Use `multipart/form-data` with `enctype="multipart/form-data"`. Large file streaming via `Transfer-Encoding: chunked` is natively supported by web servers (Nginx/Apache).
- **GraphQL**: **The Achilles' Heel.** The official spec doesn't define file uploads. The community created **`graphql-multipart-request-spec`** (using `operations`, `map`, and `files` variables), but it's hacky. Alternatively, many teams force base64 encoding of files (increases size by 33%) which is terrible for large media.
- **gRPC**: **Perfect for streaming files.** You use **Client-Streaming** RPC to chunk the file in 64KB-1MB messages. Because it uses binary frames, there is no base64 overhead or boundary parsing. Excellent for data replication, log aggregation, and large media pipelines.

---

<a id="note-section-9"></a>

### Part 9: The Network Environment Matters (Critical Decision Filter)

- **Public Internet / External Clients (Browsers, Native Apps)**: 
  - **REST** works natively. 
  - **GraphQL** works beautifully (saves mobile data). 
  - **gRPC** is **nearly impossible** directly. Browsers do not expose HTTP/2 Trailers to JavaScript. You must use **gRPC-Web**, which translates requests to HTTP/1.1 JSON or binary base64, *and* it does not support client-streaming or bidirectional streaming. This kills gRPC's main advantage.
- **Internal Data Centers / Kubernetes Clusters**: 
  - **gRPC is the default choice** because latency is low, bandwidth is cheap, and CPU efficiency is paramount. Service meshes (Istio/Linkerd) natively support gRPC load balancing (which requires client-side load balancing, not a traditional L7 proxy, because of HTTP/2 persistent connections).
- **Edge Computing / IoT devices**: 
  - **gRPC** wins easily. Protobuf messages save battery life (less radio transmission time) and RAM.

---

<a id="note-section-10"></a>

### Part 10: The Ultimate Decision Framework (Exhaustive)

Ask these 10 questions in order:

1. **Who is the consumer?** 
   - External developers / public? → **REST** (lowest friction).
   - Internal mobile/web teams? → **GraphQL** (frontend agility).
   - Backend microservices? → **gRPC** (speed).
2. **What is the network latency?**
   - High latency (mobile 3G)? → **GraphQL** or **gRPC** (minimize round-trips).
   - Low latency (datacenter)? → Any, but gRPC if scale exists.
3. **What is the data structure?**
   - Highly relational, graph-like data? → **GraphQL** (fetch nested objects naturally).
   - Flat, transactional CRUD? → **REST**.
   - Raw binary logs or media? → **gRPC** (streaming chunks).
4. **Do you need CDN caching?**
   - Yes? → **REST** is mandatory. GraphQL/gRPC will double your cloud egress costs.
5. **How big is your engineering team?**
   - Small team (< 5 devs)? → **REST**. Simplicity saves time.
   - Large, specialized frontend/backend teams? → **GraphQL** (BFF layer) or **gRPC** (polyglot).
6. **Do you need bi-directional real-time?**
   - Yes? → **gRPC** (native) beats GraphQL Subscriptions (WebSocket state) beats REST (hacky SSE).
7. **What is your primary programming language?**
   - JavaScript/Node.js? → GraphQL/REST are easy. gRPC has poor native support.
   - Go/Java/C++? → gRPC is a first-class citizen.
8. **How do you handle breaking changes?**
   - Public API with strict SLAs? → **REST** (url versioning) or **GraphQL** (deprecation).
   - Internal agile services? → **gRPC** (proto evolution without breaking).
9. **What are your debugging tools?**
   - Need `curl` and browser dev tools? → **REST** or **GraphQL**.
   - Able to deploy reflection and `grpcurl` in your dev environment? → gRPC.
10. **Do you have a BFF (Backend for Frontend) team?**
    - Yes? → They can aggregate **gRPC** services and expose **GraphQL** to the UI. This is the modern "Golden Path".

---

<a id="note-section-11"></a>

### Part 11: Real-World Hybrid Architectures (The Status Quo in Big Tech)

No modern large-scale system uses just one. Here is the standard layered approach:

- **Layer 1 (Database)**: No API interacts directly with SQL. 
- **Layer 2 (Core Domain Services)**: Written in Go/Java/C++, communicating exclusively via **gRPC**. Strict `proto` contracts. Every service has a deadlined context and uses distributed tracing (Jaeger/Zipkin) propagated via gRPC metadata. 
- **Layer 3 (Aggregation / Orchestration)**:
  - If doing event-driven, they use **gRPC Async** or Kafka.
  - For synchronous UI requests, they build a **GraphQL Federation** gateway. This gateway stitches multiple gRPC services into a single unified GraphQL schema using Apollo Federation or Hasura. 
- **Layer 4 (Edge / Gateway)**: A reverse proxy (Nginx, Envoy, or Traefik) terminates TLS.
  - If the client is a **Browser/Mobile**, the gateway exposes **GraphQL** over HTTPS.
  - If the client is a **Third-party partner**, the gateway exposes a **RESTful OpenAPI** interface. Many teams use `grpc-gateway` (a Google plugin) that automatically generates a REST API from your `.proto` definitions, so your gRPC service *also* speaks REST without rewriting any business logic.
- **Layer 5 (Client)**: The mobile/web app uses a GraphQL client (Apollo/Relay) with normalized caching to avoid network round-trips.

---

<a id="note-section-12"></a>

### Part 12: Operational Overhead & Observability

- **Logging**: REST/GraphQL logs are human-readable. gRPC logs are binary; you must decode them using `protoc --decode_raw`. Ensure you log the `grpc-status-code` instead of just HTTP 200.
- **Metrics**: gRPC has native Prometheus metrics (latency, failed streams). GraphQL requires custom resolvers to track field-level latency—which is crucial because a slow resolver causes the whole request to hang.
- **Deadlines & Timeouts**:
  - REST/GraphQL: Set a global timeout (e.g., 30s) via `x-read-timeout`.
  - gRPC: **Propagates deadlines** across service boundaries. If Client sets a 1s deadline, the first service passes it to the second service via metadata. If 1s expires midway, the second service cancels its work instantly (saving CPU). This is impossible in REST/GraphQL without manually passing header timestamps.

---

<a id="note-section-13"></a>

### Final Verdict (The "Tiny Detail" Closure)

Do not treat this as a popularity contest. 

- Choose **REST** if you are building a simple, public-facing product where cache invalidation and simplicity outweigh network efficiency. 
- Choose **GraphQL** if your UI requirements change daily, you have a dedicated frontend platform team, and you are willing to invest heavily in query cost-analysis and `dataloader` patterns.
- Choose **gRPC** if you care about **CPU cycles** more than human convenience, you operate a service mesh, and you need strict typing across dozens of polyglot teams.

**The golden rule:** Start with **REST** for MVP. As you scale, introduce **gRPC** between internal heavy-lifting services. Finally, wrap the frontend-facing side with a **GraphQL** gateway to absorb the complexity and give the UI ultimate flexibility. Never use gRPC directly on public mobile browsers, and never use GraphQL to serve public static assets.

Your architecture is a living system. These three are not enemies—they are tools in a toolbox. Use the right tool for the specific network, latency, and team dynamics of that specific endpoint.
