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
# room MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from sync.event_queue import EventQueue
from sync.state_lock import StateLock
from rooms.turn_controller import TurnController
from utils.logger import get_logger


logger = get_logger(__name__)


class GameRoom:
    def __init__(self, room_id: str):
        self.room_id = room_id
        self.players = []
        self.state = {}
        self.turn_controller = TurnController()
        self.lock = StateLock()
        self.queue = EventQueue()
    
    def add_player(self, session):
        with self.lock:
            self.players.append(session)
            session.current_room_id = self.room_id
    
    def enqueue_action(self, session, message):
        self.queue.submit(self._process_action, session,
                          message)
    
    def _process_action(self, session, message):
        with self.lock:
            player_index = self.players.index(session)

            if not self.turn_controller.is_players_turn(
                player_index
            ):
                logger.warning("Out-of-turn move rejected")
                return
            
            # Game engine hook goes here
            self.turn_controller.advance(len(self.players))
