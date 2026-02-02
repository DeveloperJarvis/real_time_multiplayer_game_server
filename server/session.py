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
# session MODULE
# --------------------------------------------------
"""
Responsibility:
- Own a client socket
- Read/write messages
- Maintain session state
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import socket

from utils.ids import generate_id
from utils.logger import get_logger
from utils.timers import now_ms


logger = get_logger(__name__)


# --------------------------------------------------
# session
# --------------------------------------------------
class Session:
    def __init__(self,
                 client_socket: socket.socket,
                 manager):
        self.socket = client_socket
        self.manager = manager

        self.session_id = generate_id("session")
        self.last_heartbeat = now_ms()
        self.active = True

    def run(self):
        try:
            while self.active:
                data = self.socket.recv(4096)
                if not data:
                    break

                self.last_heartbeat = now_ms()
                self.handle_message(data)
        except Exception as e:
            logger.exception(
                "Session error %s: %s", self.session_id, e
            )
        finally:
            self.close()
    
    def handle_message(self, raw: bytes):
        # Message parsing handled by router later
        logger.debug(
            "Received message from %s", self.session_id
        )

    def send(self, data: bytes):
        if self.active:
            self.socket.sendall(data)
    
    def is_expired(self, now_ms_value: int, 
                   timeout_ms: int = 15_000) -> bool:
        return ((now_ms_value - self.last_heartbeat)
                > timeout_ms)

    def close(self):
        if not self.active:
            return
        
        self.active = False
        try:
            self.socket.close()
        except Exception:
            pass

        self.manager.remove(self.session_id)
