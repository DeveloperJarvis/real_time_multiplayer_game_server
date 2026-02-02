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
# socker_server MODULE
# --------------------------------------------------
"""
Reponsibility:
- Own the listening socket
- Accept connections
- Delegate to `ConnectionManager`
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import socket
import threading

from server.connection_manager import ConnectionManager
from utils.logger import get_logger


logger = get_logger(__name__)


# --------------------------------------------------
# socket server
# --------------------------------------------------
class SocketServer:
    def __init__(self, host: str, port: int,
                 max_connections: int,
                 heartbeat_interval: int):
        self.host = host
        self.port = port
        self.max_connections = max_connections
        self.heartbeat_interval = heartbeat_interval

        self._socket: socket.socket | None = None
        self._running = False

        self.connection_manager = ConnectionManager(
            heartbeat_interval
        )
    
    def start(self):
        logger.info("Binding server on %s:%s",
                    self.host, self.port)
        
        self._socket = socket.socket(socket.AF_INET,
                                     socket.SOCK_STREAM)
        self._socket.setsockopt(socket.SOL_SOCKET,
                                socket.SO_REUSEADDR, 1)
        self._socket.bind((self.host, self.port))
        self._socket.listen(self.max_connections)
        self._running = True

        logger.info("Server listening for connections")

        while self._running:
            try:
                client_socket, address = self._socket.accept()
            except OSError:
                # Socket closed during shutdown
                break
            
            logger.info("Accepted connection from %s", 
                        address)
            self.connection_manager.register(client_socket)
    
    def stop(self):
        logger.info("Stopping socket server")
        self._running = False

        if self._socket:
            self._socket.close()
        
        self.connection_manager.shutdown()
