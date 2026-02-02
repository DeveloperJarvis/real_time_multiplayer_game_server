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
# two_player_demo MODULE
# --------------------------------------------------
"""
Purpose:
Demonstrates two clients, matchmaking and turn-based actions.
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

    join_lobby = {
        "message_type": "LOBBY_JOIN",
        "payload": {},
        "request_id": uuid4().hex,
        "timestamp_ms": int(time.time() * 1000),
    }

    send(sock, join_lobby)
    print("-> Joined lobby")

    try: 
        while True:
            time.sleep(5)

            move = {
                "message_type": "GAME_MOVE",
                "payload": {"move": "noop"},
                "request_id": uuid4().hex,
                "timestamp_ms": int(time.time() * 1000),
            }
            send(sock, move)
            print("-> Send move")

            sock.settimeout(0.5)
            try:
                response = recv(sock)
                if response:
                    print("<- Server: ", response)
            except socket.timeout:
                pass
    
    except KeyboardInterrupt:
        print("Client exiting")
    finally:
        sock.close()


if __name__ == "__main__":
    main()
