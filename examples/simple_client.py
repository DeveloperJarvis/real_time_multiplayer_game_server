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
# simple_client MODULE
# --------------------------------------------------
"""
Purpose:
Minimal client that connects, sends a heartbeat and listens
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import socket
import json
import time
from uuid import uuid4


HOST = "127.0.0.1"
PORT = 9000


def send(sock, message: dict):
    sock.sendall((json.dumps(message) + "\n"
                  ).encode("utf-8"))


def recv(sock):
    data = sock.recv(4096)
    if not data:
        return None
    return json.loads(data.decode("utf-8"))


def main():
    sock = socket.socket(socket.AF_INET,
                         socket.SOCK_STREAM)
    sock.connect((HOST, PORT))
    print("Connected to server")

    try:
        while True:
            heartbeat = {
                "message_type": "HEARTBEAT",
                "payload": {},
                "request_id": uuid4().hex,
                "timestamp_ms": int(time.time() * 1000),
            }
            send(sock, heartbeat)
            print("-> HEARTBEAT sent")
            time.sleep(3)
    except KeyboardInterrupt:
        print("Client shutting down")
    finally:
        sock.close()


if __name__ == "__main__":
    main()
