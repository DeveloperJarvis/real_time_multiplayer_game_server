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
# state MODULE
# --------------------------------------------------
"""
Authoritative, mutable game state (owned by server only).
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from dataclasses import dataclass, field
from typing import Dict, Any


# --------------------------------------------------
# game state
# --------------------------------------------------
@dataclass
class GameState:
    """
    Server-authoritative game state.
    """
    board: Dict[str, Any] = field(default_factory=dict)
    players: list[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)

    def copy(self) -> "GameState":
        return GameState(
            board=self.board.copy(),
            players=list(self.players),
            metadata=self.metadata.copy(),
        )
