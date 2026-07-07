import pygame
from draw import draw, draw_moves
from board import Board
from move import Move
from move_stack import MoveStack


class Game(object):
    def __init__(self, window):
        self.window = window
        self.board = Board()
        self.turn = "w"

        self.selected_pawn = None
        self.valid_moves = []

        self.states = {}
        self.moves_stack = MoveStack()

    def update(self):
        draw(self.window, self.board.board)
        if len(self.valid_moves) != 0:
            draw_moves(self.window, self.valid_moves)
        pygame.display.update()

    def deselect(self):
        self.selected_pawn = None
        self.valid_moves = []

    def change_turn(self):
        self.turn = "b" if self.turn == "w" else "w"

    def find_move(self, position, move_position):
        for move in self.valid_moves:
            if move.position == position and move.move == move_position:
                return move

    def move(self, position, move_position, skipped_list, queen):
        for skipped in skipped_list:
            self.board.remove_pawn(skipped[0])
        self.board.move_pawn(position, move_position)
        self.change_turn()
        self.moves_stack.push(Move(position, move_position, skipped_list, queen))
        self.deselect()

    def _move(self, position, move_position):
        move = self.find_move(position, move_position)
        if move is not None:
            for skipped in move.skipped:
                self.board.remove_pawn(skipped[0])
            self.board.move_pawn(position, move_position)
            self.change_turn()
            self.moves_stack.push(move)
        self.deselect()

    def select(self, position):
        if self.selected_pawn is not None:
            self._move(self.selected_pawn, position)
        elif self.board.board[position].lower() == self.turn:
            self.selected_pawn = position
            self.valid_moves = self.board.get_moves(self.selected_pawn)

    def undo_move(self):
        move = self.moves_stack.pop()
        if move is not None:
            self.board.move_pawn(move.move, move.position)
            for skipped in move.skipped:
                self.board.board[skipped[0]] = skipped[1]

            if not move.queen:
                self.board.make_pawn(move.position)

            self.change_turn()
