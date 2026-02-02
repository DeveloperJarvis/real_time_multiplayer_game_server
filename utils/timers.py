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
# timers MODULE
# --------------------------------------------------
"""
Purpose:
- Time tracking
- Turn timers
- Heartbeats
- Timeout detection
Design choice:
- `time.monotonic()` for durations (safe against clock drift)
- `time.time()` only for timestamps
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import time


def now_ms() -> time:
    """Current wall-clock time in milliseconds."""
    return int(time.time() * 1000)

# --------------------------------------------------
# timer
# --------------------------------------------------
class Timer:
    """
    Simple monotonic timer for timeout handling.

    Example:
        timer = Timer(5000)
        if timer.expired():
            handle_timeout()
    """

    def __init__(self, timeout_ms: int):
        self.timeout_ms = timeout_ms
        self._start = time.monotonic()
    
    def reset(self):
        self._start = time.monotonic()
    
    def elapsed_ms(self) -> int:
        return int((time.monotonic() - self._start) * 1000)
    
    def remaining_ms(self) -> int:
        remaining = self.timeout_ms - self.elapsed_ms()
        return max(0, remaining)
    
    def expired(self) -> bool:
        return self.elapsed_ms() >= self.timeout_ms
