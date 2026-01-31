## 📁 Project Structure

```
real_time_game_server/
│
├── main.py
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   └── constants.py
│
├── server/
│   ├── __init__.py
│   ├── socket_server.py
│   ├── connection_manager.py
│   ├── session.py
│   └── heartbeat.py
│
├── routing/
│   ├── __init__.py
│   ├── router.py
│   └── handlers/
│       ├── __init__.py
│       ├── lobby.py
│       ├── game.py
│       └── system.py
│
├── rooms/
│   ├── __init__.py
│   ├── room_manager.py
│   ├── room.py
│   └── turn_controller.py
│
├── game/
│   ├── __init__.py
│   ├── engine.py
│   ├── rules.py
│   ├── state.py
│   └── actions.py
│
├── sync/
│   ├── __init__.py
│   ├── state_lock.py
│   ├── event_queue.py
│   └── broadcaster.py
│
├── protocol/
│   ├── __init__.py
│   ├── messages.py
│   ├── serializer.py
│   └── validator.py
│
├── matchmaking/
│   ├── __init__.py
│   ├── matcher.py
│   └── queue.py
│
├── persistence/
│   ├── __init__.py
│   ├── repository.py
│   └── snapshot.py
│
├── utils/
│   ├── __init__.py
│   ├── logger.py
│   ├── timers.py
│   └── ids.py
│
├── tests/
│   ├── unit/
│   ├── integration/
│   └── load/
│
├── docs/
│   ├── architecture.md
│   ├── protocol.md
│   └── game_flow.md
│
├── README.md
├── LICENSE
└── pyproject.toml
```

---

## 🧠 Component Responsibilities (LLD View)

### `main.py`

- Entry point
- Starts server
- Initializes configuration and subsystems

---

### `config/`

- Environment configuration
- Timeouts, max players, port numbers
- Game constants

---

### `server/`

**Networking layer**

- Socket accept loop
- Client connection lifecycle
- Session creation and teardown
- Heartbeat / ping handling

---

### `routing/`

**Message dispatch layer**

- Decodes incoming messages
- Routes messages to correct domain handlers
- Keeps networking separate from game logic

---

### `rooms/`

**Game session orchestration**

- Room creation & destruction
- Player assignment
- Turn enforcement
- Room-level isolation

---

### `game/`

**Pure game logic (framework-agnostic)**

- Rules validation
- State transitions
- Action resolution
- Win/loss conditions

> This layer should have **zero networking code**

---

### `sync/`

**Concurrency & consistency**

- Serialized action execution
- State locking
- Event queues
- Broadcasting authoritative updates

---

### `protocol/`

**Client-server contract**

- Message formats
- Validation rules
- Serialization/deserialization
- Versioning support

---

### `matchmaking/`

**Player pairing**

- Queue management
- Skill / rule-based matching
- Room assignment

---

### `persistence/`

**Durability (optional)**

- Game snapshots
- Match history
- Recovery after crashes

---

### `utils/`

**Cross-cutting utilities**

- Logging
- ID generation
- Timers
- Metrics helpers

---

### `tests/`

- Unit tests (game rules, validation)
- Integration tests (server + game)
- Load / concurrency tests

---

### `docs/`

- Architecture diagrams
- Protocol definitions
- Turn lifecycle documentation

---

## 🔄 Data Flow (Simplified)

```
Client
  ↓
Socket Server
  ↓
Session
  ↓
Router
  ↓
Room
  ↓
Game Engine
  ↓
State Update
  ↓
Broadcaster
  ↓
Clients
```

---

## 🎯 Why This Structure Works (Interview Gold)

- Clear **separation of concerns**
- Game logic isolated from transport
- Easy to extend to WebSockets or gRPC
- Testable at every layer
- Scales horizontally via room isolation
