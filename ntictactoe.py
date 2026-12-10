# ntictactoe.py
# Starter Code by David Kopec
# Completed by: Miles Smith
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
# http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.
from __future__ import annotations
from enum import Enum
from board import Player, Board, Move
from typing import NamedTuple


class NTTTPlayer(Player, Enum):
    Even = "Even"
    Odd = "Odd"

    @property
    def opposite(self) -> NTTTPlayer:
        if self == NTTTPlayer.Even:
            return NTTTPlayer.Odd
        else:
            return NTTTPlayer.Even

    def __str__(self) -> str:
        return self.value


class NTTTMove(NamedTuple):
    square: int
    piece: int


class NTTTBoard(Board[NTTTMove]):
    EVENS = set([2, 4, 6, 8])
    ODDS = set([1, 3, 5, 7, 9])

    def __init__(self, position: list[int] = [0, 0, 0, 0, 0, 0, 0, 0, 0], turn: NTTTPlayer = NTTTPlayer.Odd) -> None:
        self.position: list[int] = position
        self._turn: NTTTPlayer = turn

    WINNING_LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8),
                     (0, 3, 6), (1, 4, 7), (2, 5, 8),
                     (0, 4, 8), (2, 4, 6)]

    @property
    def turn(self) -> NTTTPlayer:
        return self._turn

    def make_move(self, move: NTTTMove) -> NTTTBoard:
        temp_position: list[int] = self.position.copy()
        temp_position[move.square] = move.piece
        return NTTTBoard(temp_position, self._turn.opposite)

    @property
    def legal_moves(self) -> list[NTTTMove]:
        mine = NTTTBoard.EVENS if self._turn == NTTTPlayer.Even else NTTTBoard.ODDS
        remaining_pieces = mine - set(self.position)
        return [NTTTMove(square, piece)
                for square in range(9) if self.position[square] == 0
                for piece in sorted(remaining_pieces)]

    @property
    def is_win(self) -> bool:
        for a, b, c in NTTTBoard.WINNING_LINES:
            values = (self.position[a], self.position[b], self.position[c])
            if 0 not in values and sum(values) == 15:
                return True
        return False

    def evaluate(self, player: Player) -> float:
        if self.is_win and self._turn == player:
            return -1
        elif self.is_win and self._turn != player:
            return 1
        else:
            return 0

    def __repr__(self) -> str:
        nice_version = [str(p) if p != 0 else " " for p in self.position]
        return f"""{nice_version[0]}|{nice_version[1]}|{nice_version[2]}
-----
{nice_version[3]}|{nice_version[4]}|{nice_version[5]}
-----
{nice_version[6]}|{nice_version[7]}|{nice_version[8]}"""
