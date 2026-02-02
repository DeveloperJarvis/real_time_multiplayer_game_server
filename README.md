# 🎮 Real-Time Multiplayer Game Server

**Socket-based server for turn-based multiplayer games**
_Focus: networking, synchronization, game logic_

---

## 📌 Overview

This project is a **Real-Time Multiplayer Game Server Library** designed for **turn-based games** using persistent socket connections.
It demonstrates how to build a **server-authoritative multiplayer system** with strong guarantees around:

- Turn enforcement
- State synchronization
- Fair gameplay
- Concurrency safety

The project is intended for **learning, interviews, and system design demonstrations**, not as a drop-in production engine.

---

## 🏃🏻‍♂️ How to run

```bash
# setup env
# enable env
# run setup
pip install -e .

python main.py
# in seperate terminals
python examples\simple_client.py
python examples\stress_client.py
python examples\two_player_demo.py
```

---

```bash
# run dev setup
pip install -e .[dev]

# run tests
pytest -v
```

---

## 🧠 Key Concepts Demonstrated

- Socket-based client/server communication
- Real-time session handling
- Turn-based game orchestration
- Server-authoritative game logic
- Synchronization of shared state
- Concurrent connection management
- Deterministic game outcomes

---

## 🏗 System Architecture (High-Level)

```
Client
  ↕ (Socket)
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

Each layer has a **single responsibility**, making the system easy to reason about, extend, and test.

---

## 🧩 Core Components

### 1. Connection Manager

- Accepts socket connections
- Tracks active sessions
- Handles disconnects and heartbeats

### 2. Session

- Represents a connected player
- Maintains connection state
- Binds player identity to socket

### 3. Message Router

- Parses incoming messages
- Routes actions to correct handlers
- Separates networking from game logic

### 4. Game Room Manager

- Creates and destroys game rooms
- Assigns players to rooms
- Tracks room lifecycle

### 5. Game Room

- Holds game state
- Enforces turn order
- Synchronizes player actions

### 6. Game Engine

- Validates moves
- Applies game rules
- Produces deterministic results

### 7. State Broadcaster

- Sends authoritative updates to clients
- Keeps clients synchronized
- Handles reconnect scenarios

---

## 🔄 Turn-Based Flow

1. Client sends a move request
2. Server validates session
3. Turn controller checks turn ownership
4. Game engine validates the move
5. State is updated atomically
6. Updated state is broadcast to players
7. Turn advances

---

## 🔐 Server Authority Model

- Clients **never modify state directly**
- All moves are validated server-side
- Out-of-turn or invalid actions are rejected
- Prevents cheating and desynchronization

---

## ⚙ Synchronization & Concurrency

- One logical execution path per game room
- Serialized move processing
- Room-level locking or event queues
- Deterministic ordering of actions

---

## 🚨 Failure & Recovery Handling

- Player disconnect detection
- Optional reconnection window
- Turn timeouts
- Graceful room cleanup

---

## 📈 Scalability Considerations

- Room-based isolation
- Stateless game logic
- Horizontal scaling with sticky sessions
- Minimal per-message payloads

---

## 🧪 Intended Use Cases

- Turn-based board games
- Card games
- Strategy games
- Multiplayer game server demos
- Interview system design discussions

---

## 🧭 Non-Goals

- Real-time physics simulation
- Client-side prediction
- MMO-scale world synchronization
- Graphics or UI rendering

---

## 📜 License

This project is licensed under the **GNU General Public License v3.0 or later (GPL-3.0-or-later)**.

You are free to:

- Use
- Modify
- Redistribute

Under the terms of the GPL license.

See the LICENSE file or visit:
[https://www.gnu.org/licenses/](https://www.gnu.org/licenses/)

---

## 👤 Author

**Developer Jarvis** (Pen Name)
GitHub: [https://github.com/DeveloperJarvis](https://github.com/DeveloperJarvis)

---

## 🚀 Future Extensions

- Matchmaking service
- Spectator mode
- Replay system
- AI players
- WebSocket support
- Persistent game state storage

---

## 🏁 Summary

This project demonstrates how to design a **clean, modular, and correct multiplayer game server** with a strong emphasis on:

> Networking correctness, synchronization safety, and deterministic game logic.

Perfect for **portfolio**, **learning**, and tell-me-how-you’d-build-it interviews.
