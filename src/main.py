import os
import pygame
from game import Game
from constants import WIDTH, HEIGHT, SQUARE_SIZE, BASE_DIR
from algorithm import minimax


window = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Checkers")

MOVES_FILE = os.path.join(BASE_DIR, "moves.txt")


def get_mouse_position(position):
    x, y = position
    row = y // SQUARE_SIZE
    col = x // SQUARE_SIZE
    return row, col


def main():
    run = True
    print("Data preparing...")

    states = {}
    if os.path.exists(MOVES_FILE):
        with open(MOVES_FILE, "r") as file:
            for line_number, line in enumerate(file, start=1):
                line_parts = line.split()
                if len(line_parts) != 2:
                    print(f"Preskačem neispravnu liniju {line_number} u moves.txt")
                    continue
                try:
                    states[line_parts[0]] = float(line_parts[1])
                except ValueError:
                    print(f"Preskačem neispravnu liniju {line_number} u moves.txt")
    else:
        print("moves.txt nije pronađen, kreće se sa praznom keš memorijom stanja.")

    game = Game(window)
    game.states = states
    print(len(game.states))

    while run:
        game.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                x, y = get_mouse_position(pygame.mouse.get_pos())
                if (x + y) % 2 != 0:
                    game.select(x * 4 + y // 2)
                else:
                    game.deselect()

            if game.turn == "b":
                game_copy = Game(window)
                game_copy.board.board = game.board.deepcopy()
                game_copy.turn = "b"

                best_score, best_move = minimax(7, game.states,
                                                True, game_copy)
                if best_move is None:
                    run = False
                    game.board.check_winner()
                    if game.board.winner is not None:
                        print(game.board.winner)
                        run = False
                    else:
                        print("white is winner")
                else:
                    game.move(best_move.position, best_move.move, best_move.skipped, best_move.queen)

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 3:
                game.undo_move()
                game.undo_move()

        game.board.check_winner()
        if game.board.winner is not None:
            print(game.board.winner)
            run = False

        pygame.display.update()

    print("Quiting...")
    with open(MOVES_FILE, "w") as file:
        for state in game.states:
            file.write(state + " " + str(game.states[state]) + "\n")

    pygame.quit()


if __name__ == '__main__':
    main()
