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
# test_rules MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from game.rules import GameRules
from game.state import GameState
from game.actions import GameAction


def test_valid_action():
    state = GameState(players=["p1"])
    action = GameAction("p1", "MOVE", {})
    assert GameRules.validate(state, action)


def test_invalid_action():
    state = GameState(players=["p1"])
    action = GameAction("p2", "MOVE", {})
    assert not GameRules.validate(state, action)
