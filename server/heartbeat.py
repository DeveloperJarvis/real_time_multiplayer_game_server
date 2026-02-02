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
# heartbeat MODULE
# --------------------------------------------------
"""
Responsibility:
- Detect dead sessions
- Enforce keep-alive semantics
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import threading
import time

from utils.logger import get_logger
from utils.timers import now_ms


logger = get_logger(__name__)


# --------------------------------------------------
# heartbeat monitor
# --------------------------------------------------
class HeartbeatMonitor:
    def __init__(self, interval_seconds: int):
        self.interval = interval_seconds
        self.sessions = set()
        self.lock = threading.Lock()

        threading.Thread(target=self._run, daemon=True).start()
    
    def track(self, session):
        with self.lock:
            self.sessions.add(session)

    def _run(self):
        while True:
            time.sleep(self.interval)
            now = now_ms()

            with self.lock:
                for session in list(self.sessions):
                    if session.is_expired(now):
                        logger.warning(
                            "Heartbeat timeout for session"
                            " %s", session.session_id
                        )
                        session.close()
                        self.sessions.remove(session)
