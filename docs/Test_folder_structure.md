# Tests structure

---

## 📁 `tests/unit/`

**Goal:** Validate individual components in isolation (no sockets, no threads).

```
tests/unit/
│
├── server/
│   ├── test_connection_manager.py
│   ├── test_session.py
│   └── test_heartbeat.py
│
├── routing/
│   ├── test_router.py
│   └── test_message_handlers.py
│
├── rooms/
│   ├── test_room.py
│   ├── test_room_manager.py
│   └── test_turn_controller.py
│
├── game/
│   ├── test_engine.py
│   ├── test_rules.py
│   ├── test_state.py
│   └── test_actions.py
│
├── protocol/
│   ├── test_messages.py
│   ├── test_serializer.py
│   └── test_validator.py
│
├── sync/
│   ├── test_state_lock.py
│   └── test_event_queue.py
│
├── matchmaking/
│   ├── test_matcher.py
│   └── test_queue.py
│
├── persistence/
│   ├── test_repository.py
│   └── test_snapshot.py
│
└── utils/
    ├── test_logger.py
    ├── test_timers.py
    └── test_ids.py
```

---

## 📁 `tests/integration/`

**Goal:** Validate interactions between components (real sockets, real threads).

```
tests/integration/
│
├── test_server_startup.py
├── test_client_connection.py
├── test_lobby_flow.py
├── test_matchmaking_flow.py
├── test_room_lifecycle.py
├── test_turn_enforcement.py
├── test_state_synchronization.py
├── test_invalid_move_rejection.py
├── test_disconnect_and_reconnect.py
└── test_multiple_rooms_isolation.py
```

---

## 📁 `tests/load/`

**Goal:** Stress, scalability, and concurrency behavior.

```
tests/load/
│
├── test_concurrent_connections.py
├── test_mass_matchmaking.py
├── test_turn_throughput.py
├── test_high_latency_clients.py
├── test_room_scaling.py
├── test_broadcast_fanout.py
└── test_long_running_sessions.py
```

---

## 🧠 Test Strategy Summary

| Layer       | Focus                                |
| ----------- | ------------------------------------ |
| Unit        | Pure logic, deterministic behavior   |
| Integration | Real networking & synchronization    |
| Load        | Performance, race conditions, limits |

---

## 🎯 Interview-Ready Explanation

> “Unit tests validate game rules and state transitions.
> Integration tests verify socket communication, room orchestration, and synchronization.
> Load tests ensure the server remains stable under concurrent connections and high turn throughput.”
