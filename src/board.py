from move import Move


def even(num):
    return num % 2 == 0


def odd(num):
    return num % 2 != 0


def opposite_pawn(color):
    if color.lower() == "b":
        return "wW"
    else:
        return "bB"


class Board(object):
    def __init__(self):
        self.board = ["b"] * 12 + ["0"] * 8 + ["w"] * 12
        self.winner = None

    def white_left(self):
        return self.board.count("w") + self.board.count("W")

    def black_left(self):
        return self.board.count("b") + self.board.count("B")

    def white_queens(self):
        return self.board.count("W")

    def black_queens(self):
        return self.board.count("B")

    def deepcopy(self):
        board = []
        for pawn in self.board:
            board.append(pawn)

        return board

    def check_winner(self):
        if self.white_left() == 0:
            self.winner = "black is winner"
        if self.black_left() == 0:
            self.winner = "white is winner"
        if (self.white_left() == 1 and self.black_left() == 1
                and self.white_queens() == 1 and self.black_queens() == 1):
            self.winner = "draw"

    def make_queen(self, position):
        if self.board[position] == "b":
            self.board[position] = "B"
        if self.board[position] == "w":
            self.board[position] = "W"

    def make_pawn(self, position):
        self.board[position] = self.board[position].lower()

    def queen_check(self, position):
        if self.board[position] == "b" and position // 4 == 7:
            self.make_queen(position)
        if self.board[position] == "w" and position // 4 == 0:
            self.make_queen(position)

    def is_queen(self, position):
        return self.board[position] in "WB"

    def move_pawn(self, position, move):
        self.board[move] = self.board[position]
        self.board[position] = "0"
        self.queen_check(move)

    def get_pawn(self, position):
        if self.board[position] != "0":
            return self.board[position]

    def remove_pawn(self, position):
        self.board[position] = "0"

    def is_empty(self, position):
        if 0 <= position < len(self.board):
            return self.board[position] == "0"

    def evaluate(self):
        black_queens = self.black_queens()
        white_queens = self.white_queens()
        black_pawns = self.black_left() - black_queens
        white_pawns = self.white_left() - white_queens

        if white_pawns == 0:
            return float("inf")
        if black_pawns == 0:
            return float("-inf")

        white = [white_pawns, white_queens] + [0] * 5
        black = [black_pawns, black_queens] + [0] * 5

        def update_pawn_scores(pawn, color, other_color, scores):
            row, col = divmod(pawn, 4)
            is_queen_row = (row == 0 if color == "b" else row == 7)
            is_center = 3 <= row <= 4 and 2 <= col <= 5
            can_be_captured = (
                    (row > 0 and odd(row) and col > 0 and self.board[pawn - 5] in other_color
                        and self.is_empty(pawn + 4))
                    or (row > 0 and even(row) and col < 3 and self.board[pawn - 3] in other_color
                        and self.is_empty(pawn + 4))
                    or (row > 0 and odd(row) and col < 3 and self.board[pawn - 4] in other_color
                        and self.is_empty(pawn + 3))
                    or (row > 0 and even(row) and col > 0 and self.board[pawn - 4] in other_color
                        and self.is_empty(pawn + 5))
            )
            is_edge = (odd(row) and col == 3) or (even(row) and col == 0)
            is_blocked = (
                    (row < 7 and even(row) and col < 3 and self.board[pawn + 4] in color
                        and self.board[pawn + 5] in color)
                    or (row < 7 and odd(row) and col > 0 and self.board[pawn + 3] in color
                        and self.board[pawn + 4] in color)
            )

            if is_queen_row:
                scores[2] += 1
                scores[6] += 1
            if is_center:
                scores[3 if row <= 4 else 4] += 1
            if can_be_captured:
                scores[5] += 1
            if row > 0 and is_edge:
                scores[6] += 1
            if is_blocked:
                scores[6] += 1

        for white_pawn in self.get_all_pawns("w"):
            update_pawn_scores(white_pawn, "w", "bB", white)

        for black_pawn in self.get_all_pawns("b"):
            update_pawn_scores(black_pawn, "b", "wW", black)

        weights = [1, 1.5, 0.8, 0.5, 0.1, -0.6, 0.6]
        score = sum(weights[i] * (black[i] - white[i]) for i in range(7))

        return score

    def get_all_pawns(self, color):
        return [i for i in range(len(self.board)) if self.board[i].lower() == color]

    def get_moves(self, position):
        moves = []
        jumps = []
        if self.board[position] == "w":
            self.get_moves_white(position, moves)
            self.get_jumps_white(position, position, jumps, [])
            return moves + jumps
        if self.board[position] == "b":
            self.get_moves_black(position, moves)
            self.get_jumps_black(position, position, jumps, [])
            return moves + jumps
        if self.board[position] in "WB":
            self.get_moves_queen(position, moves)
            self.get_jumps_queen(position, position, position, jumps, [], self.board[position].lower())
            return moves + jumps

    def get_moves_white(self, position, moves):
        if self.is_empty(position - 4):
            moves.append(Move(position, position - 4, [], False))

        if odd(position // 4) and position % 4 != 0:
            if self.is_empty(position - 5):
                moves.append(Move(position, position - 5, [], False))
        elif even(position // 4) and position % 4 != 3:
            if self.is_empty(position - 3):
                moves.append(Move(position, position - 3, [], False))

        return moves

    def get_moves_black(self, position, moves):
        if self.is_empty(position + 4):
            moves.append(Move(position, position + 4, [], False))

        if odd(position // 4) and position % 4 != 0:
            if self.is_empty(position + 3):
                moves.append(Move(position, position + 3, [], False))
        elif even(position // 4) and position % 4 != 3:
            if self.is_empty(position + 5):
                moves.append(Move(position, position + 5, [], False))

        return moves

    def get_jumps_white(self, original_position, position, moves, skipped):
        if position - 7 > -1 and odd(position // 4) and self.board[position - 4] in "bB":
            if position // 4 - (position - 7) // 4 == 2 and self.is_empty(position - 7):
                skipped = skipped + [(position - 4, self.board[position - 4])]
                moves.append(Move(original_position, position - 7, skipped, False))
                self.get_jumps_white(original_position, position - 7, moves, skipped)
        if (position - 9 > -1 and odd(position // 4)
                and position % 4 != 0 and self.board[position - 5] in "bB"):
            if position // 4 - (position - 9) // 4 == 2 and self.is_empty(position - 9):
                skipped = skipped + [(position - 5, self.board[position - 5])]
                moves.append(Move(original_position, position - 9, skipped, False))
                self.get_jumps_white(original_position, position - 9, moves, skipped)
        if (position - 9 > -1 and even(position // 4)
                and self.board[position - 4] in "bB"):
            if position // 4 - (position - 9) // 4 == 2 and self.is_empty(position - 9):
                skipped = skipped + [(position - 4, self.board[position - 4])]
                moves.append(Move(original_position, position - 9, skipped, False))
                self.get_jumps_white(original_position, position - 9, moves, skipped)
        if (position - 7 > -1 and even(position // 4)
                and position % 4 != 3 and self.board[position - 3] in "bB"):
            if position // 4 - (position - 7) // 4 == 2 and self.is_empty(position - 7):
                skipped = skipped + [(position - 3, self.board[position - 3])]
                moves.append(Move(original_position, position - 7, skipped, False))
                self.get_jumps_white(original_position, position - 7, moves, skipped)

    def get_jumps_black(self, original_position, position, moves, skipped):
        if position + 7 < 32 and even(position // 4) and self.board[position + 4] in "wW":
            if (position + 7) // 4 - position // 4 == 2 and self.is_empty(position + 7):
                skipped = skipped + [(position + 4, self.board[position + 4])]
                moves.append(Move(original_position, position + 7, skipped, False))
                self.get_jumps_black(original_position, position + 7, moves, skipped)
        if (position + 9 < 32 and even(position // 4)
                and position % 4 != 3 and self.board[position + 5] in "wW"):
            if (position + 9) // 4 - position // 4 == 2 and self.is_empty(position + 9):
                skipped = skipped + [(position + 5, self.board[position + 5])]
                moves.append(Move(original_position, position + 9, skipped, False))
                self.get_jumps_black(original_position, position + 9, moves, skipped)
        if (position + 9 < 32 and odd(position // 4)
                and self.board[position + 4] in "wW"):
            if (position + 9) // 4 - position // 4 == 2 and self.is_empty(position + 9):
                skipped = skipped + [(position + 4, self.board[position + 4])]
                moves.append(Move(original_position, position + 9, skipped, False))
                self.get_jumps_black(original_position, position + 9, moves, skipped)
        if (position + 7 < 32 and odd(position // 4)
                and position % 4 != 0 and self.board[position + 3] in "wW"):
            if (position + 7) // 4 - position // 4 == 2 and self.is_empty(position + 7):
                skipped = skipped + [(position + 3, self.board[position + 3])]
                moves.append(Move(original_position, position + 7, skipped, False))
                self.get_jumps_black(original_position, position + 7, moves, skipped)

        return moves

    def get_moves_queen(self, position, moves):
        if position > 3 and self.is_empty(position - 4):
            moves.append(Move(position, position - 4, [], True))
        if position < 28 and self.is_empty(position + 4):
            moves.append(Move(position, position + 4, [], True))

        if odd(position // 4):
            if position < 28 and position % 4 != 0 and self.is_empty(position + 3):
                moves.append(Move(position, position + 3, [], True))
            if position % 4 != 0 and self.is_empty(position - 5):
                moves.append(Move(position, position - 5, [], True))
        if even(position // 4):
            if position > 3 and position % 4 != 3 and self.is_empty(position - 3):
                moves.append(Move(position, position - 3, [], True))
            if position % 4 != 3 and self.is_empty(position + 5):
                moves.append(Move(position, position + 5, [], True))

    def get_jumps_queen(self, original_position, position, last_position, moves, skipped, color):
        if position + 7 < 32 and even(position // 4) and self.board[position + 4] in opposite_pawn(color):
            if (position + 7) // 4 - position // 4 == 2 and self.is_empty(position + 7):
                if position + 7 == last_position:
                    return
                skipped = skipped + [(position + 4, self.board[position + 4])]
                moves.append(Move(original_position, position + 7, skipped, True))
                self.get_jumps_queen(original_position, position + 7, position, moves, skipped, color)
        if (position + 9 < 32 and even(position // 4)
                and position % 4 != 3 and self.board[position + 5] in opposite_pawn(color)):
            if (position + 9) // 4 - position // 4 == 2 and self.is_empty(position + 9):
                if position + 9 == last_position:
                    return
                skipped = skipped + [(position + 5, self.board[position + 5])]
                moves.append(Move(original_position, position + 9, skipped, True))
                self.get_jumps_queen(original_position, position + 9, position, moves, skipped, color)
        if position + 9 < 32 and odd(position // 4) and self.board[position + 4] in opposite_pawn(color):
            if (position + 9) // 4 - position // 4 == 2 and self.is_empty(position + 9):
                if position + 9 == last_position:
                    return
                skipped = skipped + [(position + 4, self.board[position + 4])]
                moves.append(Move(original_position, position + 9, skipped, True))
                self.get_jumps_queen(original_position, position + 9, position, moves, skipped, color)
        if (position + 7 < 32 and odd(position // 4)
                and position % 4 != 0 and self.board[position + 3] in opposite_pawn(color)):
            if (position + 7) // 4 - position // 4 == 2 and self.is_empty(position + 7):
                if position + 7 == last_position:
                    return
                skipped = skipped + [(position + 3, self.board[position + 3])]
                moves.append(Move(original_position, position + 7, skipped, True))
                self.get_jumps_queen(original_position, position + 7, position, moves, skipped, color)

        if (position - 7 > -1 and odd(position // 4)
                and self.board[position - 4] in opposite_pawn(color)):
            if position // 4 - (position - 7) // 4 == 2 and self.is_empty(position - 7):
                if last_position - 7 == position:
                    return
                skipped = skipped + [(position - 4, self.board[position - 4])]
                moves.append(Move(original_position, position - 7, skipped, True))
                self.get_jumps_queen(original_position, position - 7, position, moves, skipped, color)
        if (position - 9 > -1 and odd(position // 4)
                and position % 4 != 0 and self.board[position - 5] in opposite_pawn(color)):
            if position // 4 - (position - 9) // 4 == 2 and self.is_empty(position - 9):
                if last_position - 9 == position:
                    return
                skipped = skipped + [(position - 5, self.board[position - 5])]
                moves.append(Move(original_position, position - 9, skipped, True))
                self.get_jumps_queen(original_position, position - 9, position, moves, skipped, color)
        if position - 9 > -1 and even(position // 4) and self.board[position - 4] in opposite_pawn(color):
            if position // 4 - (position - 9) // 4 == 2 and self.is_empty(position - 9):
                if last_position - 9 == position:
                    return
                skipped = skipped + [(position - 4, self.board[position - 4])]
                moves.append(Move(original_position, position - 9, skipped, True))
                self.get_jumps_queen(original_position, position - 9, position, moves, skipped, color)
        if (position - 7 > -1 and even(position // 4)
                and position % 4 != 3 and self.board[position - 3] in opposite_pawn(color)):
            if position // 4 - (position - 7) // 4 == 2 and self.is_empty(position - 7):
                if last_position - 7 == position:
                    return
                skipped = skipped + [(position - 3, self.board[position - 3])]
                moves.append(Move(original_position, position - 7, skipped, True))
                self.get_jumps_queen(original_position, position - 7, position, moves, skipped, color)
