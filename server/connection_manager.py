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
# connection_manager MODULE
# --------------------------------------------------
"""
Responsibility:
- Track active sessions
- Spawn session threads
- Cleanup on disconnect
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import threading

from server.session import Session
from server.heartbeat import HeartbeatMonitor
from utils.logger import get_logger


logger = get_logger(__name__)


# --------------------------------------------------
# connection manager
# --------------------------------------------------
class ConnectionManager:
    def __init__(self, heartbeat_interval: int):
        self.sessions: dict[str, Session] = {}
        self.lock = threading.Lock()
        self.heartbeat_monitor = HeartbeatMonitor(
            heartbeat_interval
        )

    def register(self, client_socket):
        session = Session(client_socket, self)
        with self.lock:
            self.sessions[session.session_id] = session
    
        threading.Thread(target=session.run,
                         daemon=True).start()
        self.heartbeat_monitor.track(session)
    
    def remove(self, session_id: str):
        with self.lock:
            session = self.sessions.pop(session_id, None)
        
        if session:
            logger.info("Session removed: %s", session_id)
            session.close()
    
    def shutdown(self):
        logger.info("Shutting down all sessions")
        with self.lock:
            sessions = list(self.sessions.values())
        
        for session in sessions:
            session.close()
