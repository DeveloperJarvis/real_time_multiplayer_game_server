# --------------------------------------------------
# -*- Python -*- Compatibility Header
#
# Copyright (C) 2023 Developer Jarvis (Pen Name)
#
# This file is part of the Real-Time Multiplayer Game Server Library. This library is free
# software; you can redistribute it and/or modify it under the
# terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Real-Time Multiplayer Game Server - Socket-based server for turn-based games
#                   Skills: networking, synchronization, game logic
#
# Author: Developer Jarvis (Pen Name)
# Contact: https://github.com/DeveloperJarvis
#
# --------------------------------------------------

# --------------------------------------------------
# constants MODULE
# --------------------------------------------------
"""
- Shared constants
- Protocol values
- Defaults used across modules
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import os


# Network
DEFAULT_HOST = "0.0.0.0"
DEFAULT_PORT = 9000
DEFAULT_MAX_CONNECTIONS = 1000


# Heartbeat
HEARTBEAT_INTERVAL_SECONDS = 5
HEARTBEAT_TIMEOUT_SECONDS = 15


# Rooms
MAX_PLAYERS_PER_ROOM = 2
ROOM_RECONNECT_TIMEOUT_SECONDS = 30


# Turn handling
TURN_TIMEOUT_SECONDS = 20


# Message types
MSG_JOIN_ROOM = "JOIN_ROOM"
MSG_START_GAME = "START_GAME"
MSG_PLAYER_MOVE = "PLAYER_MOVE"
MSG_GAME_START_UPDATE = "GAME_START_UPDATE"
MSG_ERROR = "ERROR"
MSG_HEARTBEAT = "HEARTBEAT"


# Room states
ROOM_WAITING = "WAITING"
ROOM_ACTIVE = "ACTIVE"
ROOM_FINISHED = "FINISHED"


# Session states
SESSION_CONNECTED = "CONNECTED"
SESSION_DISCONNECTED = "DISCONNECTED"


# logging
PARENT_DIR = os.path.join(os.path.abspath(__file__), "..", "..")
LOG_DIR = os.path.join(PARENT_DIR, "logs")
LOG_FILE = os.path.join(LOG_DIR, "game_server.log")
