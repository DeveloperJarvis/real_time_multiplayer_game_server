# Low-Level Design (LLD): Real-Time Turn-Based Multiplayer Game Server

## 1. Overview

The system is a **socket-based multiplayer game server** that supports **real-time connections** and **turn-based gameplay**.
Clients connect via persistent sockets, join or create game rooms, and exchange structured messages to perform game actions.

The server ensures:

- **Turn enforcement**
- **State synchronization**
- **Fairness and consistency**
- **Low-latency communication**

---

## 2. Key Requirements

### Functional

- Multiple players connect concurrently
- Players can create/join game rooms
- Server enforces turn order
- Server validates moves
- Game state is synchronized across clients
- Handles player disconnects and reconnections

### Non-Functional

- Low latency
- Thread-safe state management
- Scalable to multiple rooms
- Fault tolerance for dropped connections
- Deterministic game outcomes

---

## 3. High-Level Architecture

```
Client
  ↓ (Socket)
Connection Manager
  ↓
Message Router
  ↓
Game Room Manager
  ↓
Game Engine
  ↓
State Broadcaster
```

---

## 4. Core Components

---

### 4.1 Connection Manager

**Responsibility**

- Accepts incoming socket connections
- Maintains active client sessions
- Handles heartbeat / keep-alive
- Detects disconnects

**Key Data**

- client_id → socket
- client_id → session metadata

**Concurrency Model**

- Non-blocking I/O or thread pool
- One connection = one session object

---

### 4.2 Session

Represents a connected player.

**Attributes**

- session_id
- socket reference
- player_id
- current_room_id
- last_heartbeat
- connection_state

**Responsibilities**

- Read incoming messages
- Serialize outgoing messages
- Handle reconnect logic

---

### 4.3 Message Protocol

**Message Structure**

- message_type
- payload
- request_id
- timestamp

**Examples**

- JOIN_ROOM
- START_GAME
- PLAYER_MOVE
- GAME_STATE_UPDATE
- ERROR

All messages are **server-authoritative**.

---

### 4.4 Message Router

**Responsibility**

- Parses incoming messages
- Validates message schema
- Routes messages to appropriate handlers

**Routing Logic**

- Connection events → Session handler
- Game actions → Game Room Manager
- System commands → Control handlers

---

## 5. Game Room Management

---

### 5.1 Game Room Manager

**Responsibility**

- Creates and destroys rooms
- Tracks active rooms
- Assigns players to rooms

**Data Structures**

- room_id → GameRoom
- waiting_players queue

---

### 5.2 GameRoom

Represents a single match.

**Attributes**

- room_id
- players (ordered list)
- game_state
- current_turn_index
- room_status (WAITING, ACTIVE, FINISHED)
- lock / synchronization primitive

**Responsibilities**

- Enforce turn order
- Apply validated moves
- Trigger state updates
- Handle player disconnects

---

## 6. Game Engine

---

### 6.1 Game Logic Engine

**Responsibility**

- Validates moves
- Applies game rules
- Updates game state deterministically

**Key Properties**

- Stateless logic functions
- Deterministic outcomes
- Server-authoritative decisions

---

### 6.2 Turn Controller

**Responsibilities**

- Determines whose turn it is
- Rejects out-of-turn actions
- Advances turn after valid move
- Handles timeouts

**Timeout Handling**

- Auto-skip
- Default move
- Player forfeit

---

## 7. State Synchronization

---

### 7.1 Game State

**Contents**

- Board / game variables
- Player statuses
- Turn index
- Remaining time

**Rules**

- Server is single source of truth
- Clients are read-only mirrors

---

### 7.2 State Broadcaster

**Responsibility**

- Sends updated state to all players
- Ensures ordered delivery
- Minimizes payload size

**Update Strategies**

- Full state on join/reconnect
- Delta updates during gameplay

---

## 8. Synchronization & Concurrency

---

### 8.1 Thread Safety

**Challenges**

- Multiple clients acting simultaneously
- Shared room state

**Solutions**

- Per-room locks
- Serialized message handling per room
- Event queue per game room

---

### 8.2 Ordering Guarantees

- Server timestamps all actions
- Processes one move at a time per room
- Rejects late or duplicate moves

---

## 9. Error Handling & Recovery

---

### Player Disconnect

- Pause game (optional)
- Start reconnect timer
- Forfeit after timeout

### Invalid Move

- Reject action
- Send error response
- Maintain game state

### Server Failure

- Optional state persistence
- Room recreation logic

---

## 10. Security Considerations

- Input validation
- No client-side trust
- Rate limiting
- Replay attack prevention
- Session authentication

---

## 11. Scalability Considerations

---

### Horizontal Scaling

- Sticky sessions or room-based routing
- Distributed room registry
- Load balancer with TCP affinity

### Performance

- Non-blocking sockets
- Minimal serialization
- Per-room processing queues

---

## 12. Typical Flow (Turn-Based Action)

1. Client sends PLAYER_MOVE
2. Server validates session
3. Router forwards to GameRoom
4. TurnController checks turn ownership
5. GameEngine validates move
6. State updated atomically
7. StateBroadcaster sends update
8. Turn advances

---

## 13. Design Tradeoffs

| Decision             | Reason                  |
| -------------------- | ----------------------- |
| Server-authoritative | Prevent cheating        |
| Per-room locking     | Simpler synchronization |
| Socket-based         | Low latency             |
| Turn serialization   | Deterministic state     |

---

## 14. Extensions (Optional)

- Spectator mode
- Matchmaking
- Chat service
- Replay system
- AI opponents

---

## 15. Summary

This design ensures:

- **Strong consistency**
- **Fair turn enforcement**
- **Low latency**
- **Scalable room-based architecture**

It cleanly separates:

- Networking
- Game logic
- Synchronization
- State management
