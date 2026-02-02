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
# main MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import signal
import sys
import threading
import time

from config.settings import Settings
from server.socker_server import SocketServer
from utils.logger import get_logger


logger = get_logger(__name__)


def main():
    settings = Settings.load()

    server = SocketServer(
        host=settings.HOST,
        port=settings.PORT,
        max_connections=settings.MAX_CONNECTIONS,
        heartbeat_interval=settings.HEARTBEAT_INTERVAL,
    )

    server_thread = threading.Thread(
        target=server.start,
        daemon=True,
    )
    server_thread.start()

    logger.info(
        "Game server started on %s:%s",
        settings.HOST,
        settings.PORT,
    )

    def shutdown_handler(signum, frame):
        logger.info("Shutdown signal received (%s)",
                    signum)
        server.stop()
        sys.exit(0)

    signal.signal(signal.SIGINT, shutdown_handler)
    signal.signal(signal.SIGTERM, shutdown_handler)

    # Keep main thread alive
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        shutdown_handler(signal.SIGINT, None)


if __name__ == "__main__":
    main()
