# 🎮 Game Flow Documentation

This document describes the **end-to-end flow of a turn-based game** in the Real-Time Multiplayer Game Server.

It explains how a player action travels through the system, how turns are enforced, and how state is synchronized across clients.

---

## 🧠 Core Principles

- **Server-authoritative**: Clients never mutate game state directly
- **Deterministic execution**: Same inputs always produce the same result
- **Serialized per-room processing**: One action at a time per room
- **Strong consistency**: All players see the same state

---

## 🏗 High-Level Flow

```

Client
↓ (Socket Message)
Session
↓
Message Router
↓
Game Room
↓
Event Queue (Serialized)
↓
Turn Controller
↓
Game Engine
↓
State Update
↓
State Broadcaster
↓
Clients

```

---

## 🔄 Detailed Turn-Based Action Flow

### 1. Client Sends Action

The client sends a structured message over a persistent socket:

```json
{
  "message_type": "GAME_MOVE",
  "payload": { "move": "X1" },
  "request_id": "abc123",
  "timestamp_ms": 1710000000000
}
```

---

### 2. Session Receives Message

- Raw bytes are read from the socket
- Session updates its last heartbeat timestamp
- Message is passed to the Message Router

---

### 3. Message Routing

The `MessageRouter` inspects `message_type` and dispatches:

- `LOBBY_*` → LobbyHandler
- `GAME_*` → GameHandler
- Other/system messages → SystemHandler

---

### 4. Room-Level Serialization

Each `GameRoom` owns an `EventQueue`.

- Incoming actions are **enqueued**
- Actions are processed **one at a time**
- Prevents race conditions between players

This guarantees deterministic ordering.

---

### 5. Turn Enforcement

The `TurnController` verifies:

- Which player index currently owns the turn
- Whether the action sender matches that index

If not:

- Action is rejected
- State remains unchanged

---

### 6. Rule Validation

The `GameRules` component validates:

- Player exists in game
- Action is legal for the current state

Rules are:

- Stateless
- Pure functions
- Side-effect free

---

### 7. State Transition

If valid:

- `GameEngine` applies the action
- A new `GameState` is produced (copy-on-write)
- State mutation happens atomically under lock

---

### 8. State Broadcast

The updated authoritative state is sent to:

- All players in the room
- In the same order for all clients

Clients treat this as **read-only truth**.

---

### 9. Turn Advancement

After a successful move:

- TurnController advances to the next player
- Game waits for the next action

---

## 🔌 Disconnects & Recovery

### Player Disconnect

- Session is marked inactive
- Room may pause (optional)
- Reconnect window can be applied
- Player may forfeit after timeout

### Reconnect

- Client reattaches to session
- Full game state is re-sent
- Turn resumes if applicable

---

## ⚠ Error Scenarios

| Scenario           | Result                    |
| ------------------ | ------------------------- |
| Invalid move       | Rejected, state unchanged |
| Out-of-turn action | Rejected                  |
| Duplicate message  | Ignored                   |
| Client crash       | Session cleaned safely    |

---

## ✅ Guarantees Provided

- Strong consistency
- Fair turn enforcement
- No state desynchronization
- Deterministic outcomes

---

## 🏁 Summary

This flow ensures that:

> **Every game action is validated, serialized, deterministic, and authoritative.**

The design cleanly separates:

- Networking
- Synchronization
- Turn control
- Game logic
- State distribution
