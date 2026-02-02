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
# test_turn_throughout MODULE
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


def test_turn_throughout():
    server = SocketServer("127.0.0.1", 9206, 50, 5)
    threading.Thread(target=server.start,
                     daemon=True).start()
    time.sleep(0.5)

    sock1 = socket.socket(socket.AF_INET,
                        socket.SOCK_STREAM)
    sock2 = socket.socket(socket.AF_INET,
                        socket.SOCK_STREAM)
    sock1.connect(("127.0.0.1", 9206))
    sock2.connect(("127.0.0.1", 9206))

    for _ in range(10):
        move = {
            "message_type": "GAME_MOVE",
            "payload": {"spam": True},
            "request_id": uuid4().hex,
            "timestamp_ms": int(time.time() * 1000),
        }
        sock1.sendall(json.dumps(move).encode())
        time.sleep(0.1)
    
    sock1.close()
    sock2.close()
    server.stop()

