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
# router MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from routing.handlers.game import GameHandler
from routing.handlers.lobby import LobbyHandler
from routing.handlers.system import SystemHandler
from utils.logger import get_logger


logger = get_logger(__name__)


# --------------------------------------------------
# message router
# --------------------------------------------------
class MessageRouter:
    def __init__(self, room_manager):
        self.game_handler = GameHandler(room_manager)
        self.lobby_handler = LobbyHandler(room_manager)
        self.system_handler = SystemHandler()
    
    def route(self, session, message):
        msg_type = message.message_type

        if msg_type.startswith("GAME_"):
            self.game_handler.handle(session, message)
        elif msg_type.startswith("LOBBY_"):
            self.lobby_handler.handle(session, message)
        else:
            self.system_handler.handle(session, message)