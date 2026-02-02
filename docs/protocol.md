# 📡 Network Protocol Documentation

This document defines the **wire protocol** used between clients and the server.

The protocol is:

- Simple
- Explicit
- Server-authoritative
- JSON-based (for readability)

---

## 🧩 Message Format

Every message exchanged follows the same structure:

```json
{
  "message_type": "STRING",
  "payload": {},
  "request_id": "STRING",
  "timestamp_ms": 1710000000000
}
```

---

## 📄 Field Definitions

### `message_type` (string)

Identifies the intent of the message.

Used for routing and validation.

Examples:

- `LOBBY_JOIN`
- `GAME_MOVE`
- `GAME_STATE_UPDATE`
- `HEARTBEAT`
- `ERROR`

---

### `payload` (object)

Message-specific data.

- Structure depends on message type
- Must always be JSON-serializable

---

### `request_id` (string)

Client-generated unique identifier.

Used for:

- Idempotency
- Debugging
- Request/response correlation

---

### `timestamp_ms` (number)

Client-side timestamp in milliseconds.

Used for:

- Ordering checks
- Replay prevention
- Diagnostics

---

## 🧭 Message Categories

### Lobby Messages

| Type         | Description                     |
| ------------ | ------------------------------- |
| `LOBBY_JOIN` | Join matchmaking / waiting room |

---

### Game Messages

| Type                | Description                   |
| ------------------- | ----------------------------- |
| `GAME_MOVE`         | Player attempts a game action |
| `GAME_STATE_UPDATE` | Server state broadcast        |

---

### System Messages

| Type        | Description                |
| ----------- | -------------------------- |
| `HEARTBEAT` | Keep-alive message         |
| `ERROR`     | Error response from server |

---

## 🔐 Authority Rules

- Clients **never** modify game state directly
- Server validates **every** message
- Invalid or malformed messages are rejected
- Clients must treat server state as final

---

## 🧪 Validation Rules

A message is considered valid if:

- All required fields are present
- `message_type` is recognized
- Payload schema matches expected format
- Sender session is active

Invalid messages:

- Do not affect game state
- May generate an `ERROR` response

---

## 🔄 Ordering & Delivery

- Server processes messages **per-room sequentially**
- No two actions execute concurrently in the same room
- Ordering is deterministic

---

## 🚨 Error Handling

### Example Error Message

```json
{
  "message_type": "ERROR",
  "payload": {
    "reason": "OUT_OF_TURN"
  },
  "request_id": "abc123",
  "timestamp_ms": 1710000001000
}
```

Errors are:

- Informational
- Non-fatal
- Do not change server state

---

## 🔒 Security Considerations

- No client-side trust
- All input validated
- Replay attacks mitigated via request_id + timestamp
- Rate limiting can be applied at session level

---

## 🏁 Summary

This protocol is designed to be:

- Explicit
- Predictable
- Easy to debug
- Safe against cheating and desync

> **The server is always the single source of truth.**
