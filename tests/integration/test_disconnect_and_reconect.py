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
# test_disconnect_and_reconect MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import socket
import threading
import time

from server.socker_server import SocketServer


def test_disconnect_does_not_crash_server():
    server = SocketServer("127.0.0.1", 9102, 10, 5)
    threading.Thread(target=server.start,
                     daemon=True).start()
    time.sleep(0.3)

    sock = socket.socket(socket.AF_INET,
                         socket.SOCK_STREAM)
    sock.connect(("127.0.0.1", 9102))
    sock.close()

    time.sleep(0.5)

    # Server should still accept new connections
    sock2 = socket.socket(socket.AF_INET,
                         socket.SOCK_STREAM)
    sock2.connect(("127.0.0.1", 9102))
    sock2.close()

    server.stop()
