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
# test_server_startup MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import threading
import time

from server.socker_server import SocketServer


def test_server_startup():
    server = SocketServer(
        host="127.0.0.1",
        port=0, # OS will chose a free port
        max_connections=10,
        heartbeat_interval=5,
    )
    
    thread = threading.Thread(target=server.start,
                              daemon=True)
    thread.start()

    time.sleep(0.5) # allow bind/listen

    assert thread.is_alive()
    assert server._running

    server.stop()
