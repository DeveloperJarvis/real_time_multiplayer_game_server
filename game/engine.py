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
# engine MODULE
# --------------------------------------------------
"""
Deterministic state transition engine.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from game.state import GameState
from game.actions import GameAction
from game.rules import GameRules


# --------------------------------------------------
# game engine
# --------------------------------------------------
class GameEngine:
    """
    Applies validated actions to game state.
    """

    def apply(self, state: GameState,
              action: GameAction) -> GameState:
        if not GameRules.validate(state, action):
            raise ValueError("Invalid game action")
        
        # Copy-on-write for safety
        new_state = state.copy()

        # Placeholder mutation logic
        new_state.metadata["last_action"] = {
            "player_id": action.player_id,
            "type": action.action_type,
            "payload": action.payload,
        }

        return new_state
