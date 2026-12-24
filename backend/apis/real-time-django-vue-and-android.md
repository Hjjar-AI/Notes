# Real-time features across Django, Vue and Android

This is a comprehensive reference guide for building real-time features using Django, Vue 3, and Android. It walks through the full stack, from core concepts and backend architecture to frontend clients, security, and production deployment. You can use it as a long-term reference for your project.

---

1. Core Concepts: WebSockets vs. Open Ports

A WebSocket is a communication protocol that provides a persistent, full-duplex (two-way) channel over a single TCP connection. It begins with an HTTP handshake that upgrades the connection, after which both client and server can send data at any time without the overhead of new HTTP requests.

An open port is a different, lower-level concept. It simply means a firewall allows traffic to a numbered TCP or UDP port, and a service is listening there. A WebSocket connection uses an open port, but an open port can host many protocols (HTTP, SSH, WebSockets, etc.). Closing a WebSocket does not close the listening port; that port remains open for new connections.

For your stack, the practical takeaway is that WebSockets are a protocol running over a reachable TCP port (often 443 for wss://), not a replacement for an open port itself.

2. Backend Architecture: Django Channels

Django's default WSGI server cannot handle persistent WebSocket connections. You must use Django Channels, which runs your application under ASGI (Asynchronous Server Gateway Interface), allowing it to handle both HTTP and WebSocket traffic simultaneously.

2.1 Installation and ASGI Setup

Install Channels and an ASGI server:

```bash
pip install channels[daphne] channels-redis
```

In settings.py, add daphne before django.contrib.staticfiles and configure your ASGI application:

```python
INSTALLED_APPS = [
    "daphne",  # Must be before staticfiles
    "django.contrib.staticfiles",
    "channels",
    # ... your other apps
]

ASGI_APPLICATION = "myproject.asgi.application"
```

Create or modify asgi.py to route protocols. ProtocolTypeRouter directs HTTP traffic to Django's normal views and WebSocket traffic to your Channels routing:

```python
import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack
from myapp.routing import websocket_urlpatterns

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "myproject.settings")
django_asgi_app = get_asgi_application()

application = ProtocolTypeRouter({
    "http": django_asgi_app,
    "websocket": AuthMiddlewareStack(
        URLRouter(websocket_urlpatterns)
    ),
})
```

2.2 Consumers: The WebSocket "Views"

A consumer is the ASGI equivalent of a Django view. For most cases, use AsyncWebsocketConsumer. The synchronous WebsocketConsumer exists but blocks the event loop and should be avoided unless every operation is extremely fast and CPU-bound.

A minimal notification consumer for your use case:

```python
# consumers.py
import json
from channels.generic.websocket import AsyncWebsocketConsumer

class NotificationConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # Group per user for targeted notifications
        self.group_name = f"user_{self.scope['user'].id}"
        await self.channel_layer.group_add(self.group_name, self.channel_name)
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(self.group_name, self.channel_name)

    async def notify(self, event):
        # Send the message to the WebSocket client
        await self.send(text_data=json.dumps(event["message"]))
```

2.3 Routing

WebSocket routes go in a separate routing.py, not in Django's urls.py:

```python
# myapp/routing.py
from django.urls import path
from . import consumers

websocket_urlpatterns = [
    path("ws/notifications/", consumers.NotificationConsumer.as_asgi()),
]
```

2.4 The Channel Layer: In-Memory vs. Redis

The channel layer is how consumers communicate with each other across processes. This is essential for broadcasting messages from one part of your app (e.g., a Django view or Celery task) to a WebSocket consumer.

Layer Use Case Limitations
In-Memory (channels.layers.InMemoryChannelLayer) Local development, single-process, testing Messages never leave the process. Useless in production with multiple workers.
Redis (channels_redis.core.RedisChannelLayer) Production, multiple processes, multiple servers Requires a running Redis instance. The officially maintained and recommended backend.

Redis configuration in settings.py:

```python
CHANNEL_LAYERS = {
    "default": {
        "BACKEND": "channels_redis.core.RedisChannelLayer",
        "CONFIG": {
            "hosts": [("127.0.0.1", 6379)],
        },
    },
}
```

Sending a notification from anywhere in Django (a view, a Celery task, etc.):

```python
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync

channel_layer = get_channel_layer()
async_to_sync(channel_layer.group_send)(
    f"user_{user.id}",
    {
        "type": "notify",  # Maps to the notify() method on the consumer
        "message": {"title": "Reminder", "body": "Your notification text"},
    }
)
```

3. Frontend Client: Vue 3

For a Vue 3 application, you can either use the native WebSocket API with a custom composable or leverage a library like VueUse's useWebSocket, which handles reactivity, reconnection, and state management out of the box.

3.1 Native WebSocket Composable (with Reconnection)

A robust composable with automatic reconnection:

```javascript
// composables/useNotifications.js
import { ref, onMounted, onUnmounted } from "vue";

export function useNotifications() {
  const messages = ref([]);
  const status = ref("disconnected");
  let ws = null;
  let reconnectTimer = null;
  let reconnectAttempts = 0;
  const maxReconnectDelay = 30000; // 30 seconds

  function connect() {
    const proto = location.protocol === "https:" ? "wss" : "ws";
    const url = `${proto}://${location.host}/ws/notifications/`;

    ws = new WebSocket(url);

    ws.onopen = () => {
      status.value = "connected";
      reconnectAttempts = 0;
    };

    ws.onmessage = (event) => {
      messages.value.push(JSON.parse(event.data));
    };

    ws.onclose = () => {
      status.value = "disconnected";
      scheduleReconnect();
    };

    ws.onerror = () => {
      ws.close();
    };
  }

  function scheduleReconnect() {
    if (reconnectTimer) return;
    // Exponential backoff with a cap
    const delay = Math.min(1000 * 2 ** reconnectAttempts, maxReconnectDelay);
    reconnectAttempts++;
    reconnectTimer = setTimeout(() => {
      reconnectTimer = null;
      connect();
    }, delay);
  }

  onMounted(connect);
  onUnmounted(() => {
    clearTimeout(reconnectTimer);
    ws?.close();
  });

  return { messages, status };
}
```

3.2 VueUse useWebSocket (Alternative)

If you prefer a battle-tested solution, @vueuse/core provides useWebSocket with reactive status, data, and built-in auto-reconnection options:

```javascript
import { useWebSocket } from "@vueuse/core";

const { status, data, send, open, close } = useWebSocket(
  "wss://yourdomain.com/ws/notifications/",
  {
    autoReconnect: {
      retries: 5,
      delay: 3000,
      onFailed: () => console.error("WebSocket failed to reconnect"),
    },
    onConnected: () => console.log("Connected"),
  }
);
```

4. Mobile Client: Android with OkHttp

For Android, OkHttp is the standard and most reliable WebSocket client. It handles the handshake, framing, and ping/pong keepalive, but you must implement reconnection logic yourself.

4.1 Basic OkHttp WebSocket Setup

```kotlin
val client = OkHttpClient.Builder()
    .pingInterval(30, TimeUnit.SECONDS) // Keepalive
    .build()

val request = Request.Builder()
    .url("wss://yourdomain.com/ws/notifications/")
    .addHeader("Authorization", "Bearer $token") // If using header auth
    .build()

val ws = client.newWebSocket(request, object : WebSocketListener() {
    override fun onOpen(webSocket: WebSocket, response: Response) {
        // Connection established
    }

    override fun onMessage(webSocket: WebSocket, text: String) {
        val json = JSONObject(text)
        // Handle notification
    }

    override fun onFailure(webSocket: WebSocket, t: Throwable, response: Response?) {
        // Connection failed - schedule reconnect
    }

    override fun onClosed(webSocket: WebSocket, code: Int, reason: String) {
        // Connection closed normally
    }
})
```

4.2 Reconnection with Exponential Backoff

Mobile networks are unreliable. You must implement reconnection with exponential backoff and jitter to avoid overwhelming your server when many clients reconnect simultaneously.

```kotlin
private var reconnectAttempt = 0
private val maxBackoff = 30_000L // 30 seconds

private fun scheduleReconnect() {
    val backoff = minOf(
        1000L * 2.0.pow(reconnectAttempt).toLong(),
        maxBackoff
    )
    val jitter = (backoff * 0.2 * Random.nextDouble()).toLong()
    val delay = backoff + jitter
    reconnectAttempt++

    Handler(Looper.getMainLooper()).postDelayed({
        connectWebSocket()
    }, delay)
}
```

4.3 Critical Mobile Considerations

· Background limitations: A WebSocket connection cannot keep your app alive in the background. Android will kill it. WebSockets are for foreground, in-app real-time updates only.
· FCM for background: For notifications when the app is closed, you must use Firebase Cloud Messaging (FCM) (see Section 6).
· Main thread: WebSocket callbacks (like onMessage) arrive on a background thread. You must switch to the main thread before updating UI.
· Connection cleanup: Before reconnecting, always cancel or close the old WebSocket to avoid leaking file descriptors.

5. Authentication Across the Stack

WebSocket handshakes in browsers cannot set custom headers (like Authorization). You need a strategy that works for both Vue (browser) and Android.

5.1 Recommended: JWT via Sec-WebSocket-Protocol Subprotocol

This is the cleanest method because it keeps the token out of URLs and server access logs.

· Vue Client: The token is sent as a subprotocol.
  ```javascript
  const ws = new WebSocket("wss://yourdomain.com/ws/notifications/", [
    "app.v1", // A fixed subprotocol
    `jwt.${accessToken}`, // The token as a second subprotocol
  ]);
  ```
· Django Middleware: Read the token from the Sec-WebSocket-Protocol header, validate it, and populate scope['user'].
· Android Client: OkHttp can send standard headers, so you can use Authorization: Bearer <token> directly, which is simpler.

5.2 Alternative: Token in Query String

wss://yourdomain.com/ws/notifications/?token=abc123

This is simple but not recommended for production because tokens can leak into server logs, browser history, and proxy logs. Use it only for quick prototyping.

5.3 For Django Channels

Regardless of how the token arrives, your Channels middleware must authenticate the user and set scope['user']. Use AuthMiddlewareStack for session-based auth, or write a custom middleware for JWT. Libraries like django-channels-jwt-stateless can help by verifying the JWT signature without a database query on every handshake.

6. The Hybrid Notification Strategy: WebSockets + FCM

This is the most critical architectural decision for your Android app. A WebSocket alone cannot deliver notifications when the app is backgrounded or closed. FCM alone can have delivery delays at scale. The production solution is a hybrid approach.

App State Delivery Mechanism Purpose
Foreground WebSocket Instant, in-app UI updates. The connection is alive.
Background / Closed FCM Push Wake up the device and show a system notification.

6.1 The "Wake-Up Call" Pattern

Do not send the full notification payload via FCM. Instead, send a minimal, silent data payload that acts as a signal:

1. Your Django backend sends a notification via FCM to the device.
2. The FCM message contains no user-visible content, just a signal like {"type": "sync", "entity_id": 123}.
3. When the Android app receives this FCM message (even in the background), it wakes up briefly and fetches the actual notification content from your API or re-establishes the WebSocket connection.

This pattern leverages FCM's reliable wake-up mechanism while using your own fast WebSocket/API channel for the actual data transfer, eliminating the 5-10 minute delays that can occur with pure FCM delivery at scale.

7. Production Deployment and Scaling

7.1 Server Stack

You cannot use Gunicorn for WebSockets. Your stack should be:

Client → Nginx (TLS termination) → Daphne/Uvicorn (ASGI) → Django Channels

· ASGI Server: Daphne (official Channels server) or Uvicorn (high-performance, uvloop-based).
· Reverse Proxy: Nginx must be configured to forward the Upgrade and Connection headers for WebSocket connections.

7.2 Nginx WebSocket Proxy Configuration

```nginx
location /ws/ {
    proxy_pass http://127.0.0.1:8001; # Your Daphne/Uvicorn port
    proxy_http_version 1.1;
    proxy_set_header Upgrade $http_upgrade;
    proxy_set_header Connection "upgrade";
    proxy_set_header Host $host;
    proxy_set_header X-Real-IP $remote_addr;
}
```

If you use JWT via Sec-WebSocket-Protocol, ensure Nginx passes that header through to your ASGI server.

7.3 Scaling Horizontally

To run multiple Daphne/Uvicorn workers or multiple servers, you must use the Redis channel layer. The in-memory layer is per-process and will fail to deliver broadcasts between workers.

With Redis, group_send publishes to a Redis channel, and every worker subscribed to that group receives the message, regardless of which server the client is connected to.

8. Quick Reference: Best Practices Checklist

· Backend: Use AsyncWebsocketConsumer, never the sync version for I/O-bound work.
· Backend: Never call the Django ORM directly in an async consumer. Use database_sync_to_async to avoid blocking the event loop.
· Channel Layer: In-memory for dev, Redis for production if you have more than one worker.
· Auth: Prefer JWT via Sec-WebSocket-Protocol for browser clients to keep tokens out of URLs.
· Vue: Implement exponential backoff for reconnection. Cap the delay (e.g., 30 seconds) to avoid multi-minute gaps.
· Android: Use OkHttp with pingInterval for keepalive. Implement exponential backoff with jitter for reconnection.
· Android: WebSockets are foreground-only. Use FCM for background/closed delivery.
· Notifications: Adopt the hybrid "wake-up call" pattern: FCM for background wake-up, WebSocket/API for foreground data.
· Deployment: Use Nginx to terminate TLS and forward WebSocket upgrade headers to Daphne/Uvicorn.

This guide should serve as a complete reference for your Django + Vue 3 + Android real-time application.
