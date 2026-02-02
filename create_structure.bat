@echo off

REM Root directory
@REM set ROOT=real_time_multiplayer_game_server
set ROOT=.

REM Create directories if they do not exist
call :create_folder "%ROOT%"
call :create_folder "%ROOT%\config"
call :create_folder "%ROOT%\docs"
call :create_folder "%ROOT%\examples"
call :create_folder "%ROOT%\game"
call :create_folder "%ROOT%\logs"
call :create_folder "%ROOT%\matchmaking"
call :create_folder "%ROOT%\persistence"
call :create_folder "%ROOT%\protocol"
call :create_folder "%ROOT%\routing"
call :create_folder "%ROOT%\rooms"
call :create_folder "%ROOT%\server"
call :create_folder "%ROOT%\sync"
call :create_folder "%ROOT%\tests"
call :create_folder "%ROOT%\utils"
call :create_folder "%ROOT%\routing\handlers"
call :create_folder "%ROOT%\tests\integration"
call :create_folder "%ROOT%\tests\load"
call :create_folder "%ROOT%\tests\unit"
call :create_folder "%ROOT%\tests\unit\game"
call :create_folder "%ROOT%\tests\unit\matchmaking"
call :create_folder "%ROOT%\tests\unit\persistence"
call :create_folder "%ROOT%\tests\unit\protocol"
call :create_folder "%ROOT%\tests\unit\rooms"
call :create_folder "%ROOT%\tests\unit\routing"
call :create_folder "%ROOT%\tests\unit\server"
call :create_folder "%ROOT%\tests\unit\sync"
call :create_folder "%ROOT%\tests\unit\utils"

REM Create files only if they do not exist
REM Python source files (with header)
call :create_py_file "%ROOT%\main.py"
call :create_py_file "%ROOT%\setup.py"

call :create_py_file "%ROOT%\config\__init__.py"
call :create_py_file "%ROOT%\config\constants.py"
call :create_py_file "%ROOT%\config\settings.py"

call :create_py_file "%ROOT%\examples\simple_client.py"
call :create_py_file "%ROOT%\examples\stress_client.py"
call :create_py_file "%ROOT%\examples\two_player_demo.py"

call :create_py_file "%ROOT%\game\__init__.py"
call :create_py_file "%ROOT%\game\actions.py"
call :create_py_file "%ROOT%\game\engine.py"
call :create_py_file "%ROOT%\game\rules.py"
call :create_py_file "%ROOT%\game\state.py"

call :create_py_file "%ROOT%\matchmaking\__init__.py"
call :create_py_file "%ROOT%\matchmaking\matcher.py"
call :create_py_file "%ROOT%\matchmaking\queue.py"

call :create_py_file "%ROOT%\persistence\__init__.py"
call :create_py_file "%ROOT%\persistence\repository.py"
call :create_py_file "%ROOT%\persistence\snapshot.py"

call :create_py_file "%ROOT%\protocol\__init__.py"
call :create_py_file "%ROOT%\protocol\messages.py"
call :create_py_file "%ROOT%\protocol\serializer.py"
call :create_py_file "%ROOT%\protocol\validator.py"

call :create_py_file "%ROOT%\routing\__init__.py"
call :create_py_file "%ROOT%\routing\router.py"
call :create_py_file "%ROOT%\routing\handlers\__init__.py"
call :create_py_file "%ROOT%\routing\handlers\game.py"
call :create_py_file "%ROOT%\routing\handlers\lobby.py"
call :create_py_file "%ROOT%\routing\handlers\system.py"

call :create_py_file "%ROOT%\rooms\__init__.py"
call :create_py_file "%ROOT%\rooms\room.py"
call :create_py_file "%ROOT%\rooms\room_manager.py"
call :create_py_file "%ROOT%\rooms\turn_controller.py"

call :create_py_file "%ROOT%\server\__init__.py"
call :create_py_file "%ROOT%\server\connection_manager.py"
call :create_py_file "%ROOT%\server\heartbeat.py"
call :create_py_file "%ROOT%\server\session.py"
call :create_py_file "%ROOT%\server\socker_server.py"

call :create_py_file "%ROOT%\sync\__init__.py"
call :create_py_file "%ROOT%\sync\broadcaster.py"
call :create_py_file "%ROOT%\sync\event_queue.py"
call :create_py_file "%ROOT%\sync\state_lock.py"

call :create_py_file "%ROOT%\utils\__init__.py"
call :create_py_file "%ROOT%\utils\ids.py"
call :create_py_file "%ROOT%\utils\logger.py"
call :create_py_file "%ROOT%\utils\timers.py"

call :create_py_file "%ROOT%\tests\__init__.py"
call :create_py_file "%ROOT%\tests\integration\__init__.py"
call :create_py_file "%ROOT%\tests\integration\test_client_connection.py"
call :create_py_file "%ROOT%\tests\integration\test_disconnect_and_reconect.py"
call :create_py_file "%ROOT%\tests\integration\test_invalid_move_rejection.py"
call :create_py_file "%ROOT%\tests\integration\test_lobby_flow.py"
call :create_py_file "%ROOT%\tests\integration\test_matchmaking_flow.py"
call :create_py_file "%ROOT%\tests\integration\test_multiple_rooms_isolation.py"
call :create_py_file "%ROOT%\tests\integration\test_room_lifecycle.py"
call :create_py_file "%ROOT%\tests\integration\test_server_startup.py"
call :create_py_file "%ROOT%\tests\integration\test_state_synchronization.py"
call :create_py_file "%ROOT%\tests\integration\test_turn_enforcement.py"
call :create_py_file "%ROOT%\tests\load\__init__.py"
call :create_py_file "%ROOT%\tests\load\test_broadcast_fannout.py"
call :create_py_file "%ROOT%\tests\load\test_concurrent_connections.py"
call :create_py_file "%ROOT%\tests\load\test_high_latency_clients.py"
call :create_py_file "%ROOT%\tests\load\test_long_running_sessions.py"
call :create_py_file "%ROOT%\tests\load\test_mass_matchmaking.py"
call :create_py_file "%ROOT%\tests\load\test_room_scaling.py"
call :create_py_file "%ROOT%\tests\load\test_turn_throughout.py"
call :create_py_file "%ROOT%\tests\unit\__init__.py"
call :create_py_file "%ROOT%\tests\unit\game\__init__.py"
call :create_py_file "%ROOT%\tests\unit\game\test_actions.py"
call :create_py_file "%ROOT%\tests\unit\game\test_engine.py"
call :create_py_file "%ROOT%\tests\unit\game\test_rules.py"
call :create_py_file "%ROOT%\tests\unit\game\test_state.py"
call :create_py_file "%ROOT%\tests\unit\matchmaking\__init__.py"
call :create_py_file "%ROOT%\tests\unit\matchmaking\test_matcher.py"
call :create_py_file "%ROOT%\tests\unit\matchmaking\test_queue.py"
call :create_py_file "%ROOT%\tests\unit\persistence\__init__.py"
call :create_py_file "%ROOT%\tests\unit\persistence\test_repository.py"
call :create_py_file "%ROOT%\tests\unit\persistence\test_snapshot.py"
call :create_py_file "%ROOT%\tests\unit\protocol\__init__.py"
call :create_py_file "%ROOT%\tests\unit\protocol\test_messages.py"
call :create_py_file "%ROOT%\tests\unit\protocol\test_serializer.py"
call :create_py_file "%ROOT%\tests\unit\protocol\test_validator.py"
call :create_py_file "%ROOT%\tests\unit\rooms\__init__.py"
call :create_py_file "%ROOT%\tests\unit\rooms\test_room.py"
call :create_py_file "%ROOT%\tests\unit\rooms\test_room_manager.py"
call :create_py_file "%ROOT%\tests\unit\rooms\test_turn_controller.py"
call :create_py_file "%ROOT%\tests\unit\routing\__init__.py"
call :create_py_file "%ROOT%\tests\unit\routing\test_message_handlers.py"
call :create_py_file "%ROOT%\tests\unit\routing\test_router.py"
call :create_py_file "%ROOT%\tests\unit\server\__init__.py"
call :create_py_file "%ROOT%\tests\unit\server\test_connection_manager.py"
call :create_py_file "%ROOT%\tests\unit\server\test_heartbeat.py"
call :create_py_file "%ROOT%\tests\unit\server\test_session.py"
call :create_py_file "%ROOT%\tests\unit\sync\__init__.py"
call :create_py_file "%ROOT%\tests\unit\sync\test_event_queue.py"
call :create_py_file "%ROOT%\tests\unit\sync\test_state_lock.py"
call :create_py_file "%ROOT%\tests\unit\utils\__init__.py"
call :create_py_file "%ROOT%\tests\unit\utils\test_ids.py"
call :create_py_file "%ROOT%\tests\unit\utils\test_logger.py"
call :create_py_file "%ROOT%\tests\unit\utils\test_timers.py"

REM Non-Python files (empty)
call :create_file "%ROOT%\docs\game_flow.md"
call :create_file "%ROOT%\docs\protocol.md"

call :create_file "%ROOT%\examples\README.md"

call :create_file "%ROOT%\logs\game_server.log"

call :create_file "%ROOT%\requirements.txt"
call :create_file "%ROOT%\README.md"
call :create_file "%ROOT%\LICENSE"

echo Folder structure created (existing files and folders were preserved).
goto :eof

REM -------------------------------------------
REM Create folders if does not exist
REM -------------------------------------------

:create_folder
if not exist "%~1" (
    mkdir "%~1"
)

REM -------------------------------------------
REM Create empty file if it does not exist
REM -------------------------------------------

:create_file
if not exist "%~1" (
    type nul > "%~1"
)

exit /b

REM -------------------------------------------
REM Create python file with GPL header
REM -------------------------------------------
:create_py_file
if exist "%~1" exit /b

set FILEPATH=%~1
set FILENAME=%~n1

(
echo # --------------------------------------------------
echo # -*- Python -*- Compatibility Header
echo #
echo # Copyright ^(C^) 2023 Developer Jarvis ^(Pen Name^)
echo #
echo # This file is part of the Real-Time Multiplayer Game Server Library. This library is free
echo # software; you can redistribute it and/or modify it under the
echo # terms of the GNU General Public License as published by the
echo # Free Software Foundation; either version 3, or ^(at your option^)
echo # any later version.
echo #
echo # This program is distributed in the hope that it will be useful,
echo # but WITHOUT ANY WARRANTY; without even the implied warranty of
echo # MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
echo # GNU General Public License for more details.
echo #
echo # You should have received a copy of the GNU General Public License
echo # along with this program. If not, see ^<https://www.gnu.org/licenses/^>.
echo #
echo # SPDX-License-Identifier: GPL-3.0-or-later
echo #
echo # Real-Time Multiplayer Game Server - Socket-based server for turn-based games
echo #                   Skills: networking, synchronization, game logic
echo #
echo # Author: Developer Jarvis ^(Pen Name^)
echo # Contact: https://github.com/DeveloperJarvis
echo #
echo # --------------------------------------------------
echo.
echo # --------------------------------------------------
echo # %FILENAME%% MODULE
echo # --------------------------------------------------
echo.
echo # --------------------------------------------------
echo # imports
echo # --------------------------------------------------
echo.
) > "%FILEPATH%"

exit /b