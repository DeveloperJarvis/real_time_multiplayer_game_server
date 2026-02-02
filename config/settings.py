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
# settings MODULE
# --------------------------------------------------
"""
- Centralized runtime configuration
- Environment overrides
- Immutable settings object
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import os
from dataclasses import dataclass

from config.constants import (
    DEFAULT_HOST,
    DEFAULT_PORT,
    DEFAULT_MAX_CONNECTIONS,
    HEARTBEAT_INTERVAL_SECONDS,
)


# --------------------------------------------------
# settings
# --------------------------------------------------
@dataclass(frozen=True)
class Settings:
    HOST: str
    PORT: str
    MAX_CONNECTIONS: int
    HEARTBEAT_INTERVAL: int
    DEBUG: bool

    @staticmethod
    def load() -> "Settings":
        return Settings(
            HOST=os.getenv("GAME_SERVER_HOST",
                           DEFAULT_HOST),
            PORT=int(os.getenv("GAME_SERVER_PORT",
                               DEFAULT_PORT)),
            MAX_CONNECTIONS=int(
                os.getenv("GAME_SERVER_MAX_CONNECTIONS",
                          DEFAULT_MAX_CONNECTIONS)
            ),
            HEARTBEAT_INTERVAL=(
                os.getenv("GAME_SERVER_HEARTBEAT_INTERVAL",
                          HEARTBEAT_INTERVAL_SECONDS)
            ),
            DEBUG=os.getenv("GAME_SERVER_DEBUG",
                            "false").lower() == "true",
        )
