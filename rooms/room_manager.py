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
# room_manager MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from rooms.room import GameRoom
from utils.ids import generate_id


# --------------------------------------------------
# game room manager
# --------------------------------------------------
class GameRoomManager:
    def __init__(self):
        self.rooms: dict[str, GameRoom] = {}
        self.waiting_room: GameRoom | None = None
    
    def create_room(self) -> GameRoom:
        room_id = generate_id("room")
        room = GameRoom(room_id)
        self.rooms[room_id] = room
        return room
    
    def join_or_create(self, session):
        if not self.waiting_room:
            room_id = generate_id("room")
            self.waiting_room = GameRoom(room_id)
            self.rooms[room_id] = self.waiting_room
        
        self.waiting_room.add_player(session)

        if len(self.waiting_room.players) >= 2:
            self.waiting_room = None
    
    def get_room(self, room_id: str) -> GameRoom | None:
        return self.rooms.get(room_id)
