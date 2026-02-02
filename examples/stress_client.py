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
# stress_client MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import socket
import json
import threading
import time
from uuid import uuid4


HOST = "127.0.0.1"
PORT = 9000
CLIENT_COUNT = 50


def client_worker(index: int):
    try:
        sock = socket.socket(socket.AF_INET,
                             socket.SOCK_STREAM)
        sock.connect((HOST, PORT))

        join = {
            "message": "LOBBY_JOIN",
            "payload": {},
            "request_id": uuid4().hex,
            "timestamp_ms": int(time.time() * 1000),
        }
        sock.sendall((json.dumps(join) + "\n"
                      ).encode("utf-8"))
        
        for _ in range(5):
            move = {
                "message_type": "GAME_MOVE",
                "payload": {"move": "noop"},
                "request_id": uuid4().hex,
                "timestamp_ms": int(time.time() * 1000),
            }
            sock.sendall((json.dumps(move) + "\n"
                          ).encode("utf-8"))
            time.sleep(0.5)
        
        sock.close()
        print(f"[Client {index}] done")
    
    except Exception as e:
        print(f"[Client {index}] error: ", e)


def main():
    threads = []
    start = time.time()

    for i in range(CLIENT_COUNT):
        t = threading.Thread(target=client_worker,
                             args=(i,))
        t.start()
        threads.append(t)
    
    for t in threads:
        t.join()
    
    duration = time.time() - start
    print(f"Stress test complete in {duration:.2f}s")


if __name__ == "__main__":
    main()
