from constants import *


def draw_squares(window):
    window.fill(DARK_BROWN)
    for row in range(ROWS):
        for column in range(row % 2, ROWS, 2):
            pygame.draw.rect(window, LIGHT_BROWN,
                             (row * SQUARE_SIZE, column * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))


def pawn_draw(window, pawn, row, column):
    if pawn == "0":
        return

    radius = SQUARE_SIZE // 2 - 10
    x = SQUARE_SIZE * column + SQUARE_SIZE // 2
    y = SQUARE_SIZE * row + SQUARE_SIZE // 2

    if pawn == "w" or pawn == "W":
        pygame.draw.circle(window, WHITE_BORDER, (x, y), radius + 5)
        pygame.draw.circle(window, WHITE, (x, y), radius)
        if pawn == "W":
            window.blit(BLACK_CROWN,
                        (x - BLACK_CROWN.get_width() // 2, y - BLACK_CROWN.get_height() // 2))
    if pawn == "b" or pawn == "B":
        pygame.draw.circle(window, BLACK_BORDER, (x, y), radius + 5)
        pygame.draw.circle(window, BLACK, (x, y), radius)
        if pawn == "B":
            window.blit(WHITE_CROWN,
                        (x - WHITE_CROWN.get_width() // 2, y - WHITE_CROWN.get_height() // 2))


def draw_moves(window, moves):
    radius = SQUARE_SIZE // 2 - 10

    for current in moves:
        move = current.move
        y = move // 4
        if y % 2 == 0:
            x = (move % 4) * 2 + 1
        else:
            x = (move % 4) * 2
        pygame.draw.circle(window, GREY, (x * SQUARE_SIZE + SQUARE_SIZE // 2,
                                          y * SQUARE_SIZE + SQUARE_SIZE // 2), radius)


def draw(window, board):
    draw_squares(window)
    for row in range(ROWS - 1, -1, -1):
        for col in range(COLUMNS - 1, -1, -1):
            if row % 2 == 0 and col % 2 == 0:
                pawn_draw(window, board[row * 4 + col // 2], row, col + 1)
            elif row % 2 == 1 and col % 2 == 1:
                pawn_draw(window, board[row * 4 + col // 2], row, col - 1)
