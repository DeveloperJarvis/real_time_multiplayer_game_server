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
# matcher MODULE
# --------------------------------------------------
"""
Room-agnostic matching logic.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from matchmaking.queue import MatchmakingQueue
from rooms.room_manager import GameRoomManager


# --------------------------------------------------
# matcher
# --------------------------------------------------
class Matcher:
    def __init__(self, room_manager: GameRoomManager,
                 players_per_match: int = 2):
        self.queue = MatchmakingQueue()
        self.room_manager = room_manager
        self.players_per_match = players_per_match
    
    def add_player(self, session):
        self.queue.enqueue(session)
        self._try_match()
    
    def _try_match(self):
        if self.queue.size() < self.players_per_match:
            return
        
        players = []
        for _ in range(self.players_per_match):
            session = self.queue.dequeue()
            if session:
                players.append(session)
        
        if players:
            room = self.room_manager.create_room()
            for session in players:
                room.add_player(session)
