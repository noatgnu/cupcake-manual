Title: Real-time updates
Order: 05b
Summary: The backend's websockets: their addresses, how they sign in, the groups they join, and how the backend and the libraries use them.

Notifications, messages, task progress, session timers and calls reach the apps over websockets, served by Django
Channels next to the REST API. `cupcake_vanilla/asgi.py` sends websocket connections through
`AllowedHostsOriginValidator` and `JWTAuthMiddleware` (`ccv/middleware.py`) to the routes of every app, and the
channel layer is Redis (`CHANNEL_LAYERS` in `cupcake_vanilla/settings.py`). Nginx passes `/ws/` to the backend.

## Addresses

`ccc/websocket_routing.py` collects the `websocket_urlpatterns` of each app's `routing.py` and puts them under
`ws/<app>/`.

| Address | Consumer | Carries |
|---|---|---|
| `ws/ccc/notifications/` | `ccc.consumers.NotificationConsumer` | Notifications, metadata table changes, background task progress, plugin updates |
| `ws/ccc/admin/` | `ccc.consumers.AdminNotificationConsumer` | Messages for staff; other users are closed with code 4003 |
| `ws/ccmc/communications/` | `ccmc.consumers.CommunicationConsumer` | New messages and notifications of Mint Chocolate |
| `ws/ccmc/webrtc/<session id>/` | `ccmc.consumers.WebRTCSignalConsumer` | Offers, answers and ICE candidates of a call on a session |
| `ws/ccrv/timekeepers/` | `ccrv.consumers.TimeKeeperConsumer` | Timers started, stopped and changed |

## Signing in

A connection sends its JWT access token as `?token=` or as a websocket subprotocol; a device token also works.
The browser's origin must be one of `ALLOWED_HOSTS`. From `test_websocket.py` in the client tests:

```python
uri = cupcake_url.replace("http", "ws", 1) + f"ws/ccc/notifications/?token={tokens['access']}"
with connect(uri, additional_headers={"Origin": cupcake_url.rstrip("/")}, open_timeout=15) as websocket:
    assert websocket.protocol.state.name == "OPEN"
```

## Groups

Each connection joins Channels groups, and the backend sends to a group.

| Group | Joined by |
|---|---|
| `user_<id>`, `lab_group_<id>`, `global_notifications` | Every connection to `ws/ccc/notifications/` |
| `metadata_table_<id>` | A connection that sends `{"type": "subscribe", "subscription_type": "metadata_table_updates", "table_id": <id>}` |
| `async_tasks_user_<id>` | A connection that subscribes with `"subscription_type": "async_task_updates"` |
| `admin_notifications` | Every connection to `ws/ccc/admin/` |
| `ccmc_user_<id>`, `ccmc_thread_<id>` | Connections to `ws/ccmc/communications/`, and the threads they open |
| `webrtc_session_<id>`, `webrtc_<peer id>` | Each person in a call, and each peer for signals meant only for it |
| `ccrv_user_<id>` | Every connection to `ws/ccrv/timekeepers/` |

## Sending from the backend

`ccc/notification_service.py` sends to a group with `async_to_sync(channel_layer.group_send)`: `notify_user`,
`notify_users`, `notify_group`, `notify_global` and `notify_admins`. A background task's status (`AsyncTaskStatus`
in `ccc/models.py`) sends its state to `async_tasks_user_<id>` with `send_websocket_update` each time
it starts, makes progress, finishes, fails or is cancelled. `ccmc/signals.py` sends new
messages and notifications, and `ccrv/signals.py` with `ccrv/websocket_utils.py` sends timer changes. Each consumer
has a handler for each message `type` it is sent; a new kind of message needs a group, a sender and a handler.

## In the libraries

| Library | Service | Address |
|---|---|---|
| `cupcake-core` | `WebSocketService` | `ws/ccc/notifications/`, or the endpoint given as `WEBSOCKET_ENDPOINT` |
| `cupcake-macaron` | `CCMNotificationWebSocketService` | `ws/ccc/notifications/` |
| `cupcake-mint-chocolate` | `CommunicationWebSocketService` | `ws/ccmc/communications/` |
| `cupcake-mint-chocolate` | `WebRTCSignallingService` | `ws/ccmc/webrtc/<session id>/` |
| `cupcake-red-velvet` | `CCRVNotificationWebSocketService` | `ws/ccc/notifications/` |
| `cupcake-red-velvet` | `TimeKeeperWebSocketService` | `ws/ccrv/timekeepers/` |

The base address comes from the app's `environment.websocketUrl`.

## Tests

`test_websocket.py` checks that a signed-in client can connect. `test_webrtc.py` runs calls with several people:
who may join, that signals reach only their peer, that leaving is announced, who may end a call, and the TURN
server's credentials. `test_webrtc_browser.py` opens a session's Live Session panel in a browser for
each of four people, with a fake camera and microphone, and checks that they connect and what each may send.
