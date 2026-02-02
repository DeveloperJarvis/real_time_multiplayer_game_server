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
# test_high_latency_clients MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import socket
import json
import threading
import time
from uuid import uuid4

from server.socker_server import SocketServer


def test_high_latency_clients():
    server = SocketServer("127.0.0.1", 9202, 50, 5)
    threading.Thread(target=server.start,
                     daemon=True).start()
    time.sleep(0.5)

    def slow_client():
        sock = socket.socket(socket.AF_INET,
                            socket.SOCK_STREAM)
        sock.connect(("127.0.0.1", 9202))

        for _ in range(3):
            time.sleep(2)   # artificial latency
            msg = {
                "message_type": "GAME_MOVE",
                "payload": {"slow": True},
                "request_id": uuid4().hex,
                "timestamp_ms": int(time.time() * 1000),
            }
            sock.sendall(json.dumps(msg).encode())

        sock.close()
    
    threads = [threading.Thread(target=slow_client)
               for _ in range(5)]
    for t in threads:
        t.start()
    for t in threads:
        t.join()
    
    server.stop()
