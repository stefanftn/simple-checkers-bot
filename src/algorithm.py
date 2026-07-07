def get_best_move(score, move_score, best_move, current_move, compare):
    if compare(score, move_score):
        return move_score, current_move
    return score, best_move


def minimax(depth, states, max_player, game, alpha=float('-inf'), beta=float('inf')):
    if depth == 0 or game.board.winner is not None:
        table = "".join(game.board.board)
        if table in states:
            return states[table], None
        else:
            score = game.board.evaluate()
            states[table] = score
            return score, None

    pawns = game.board.get_all_pawns(game.turn)
    moves = [move for pawn in pawns for move in game.board.get_moves(pawn)]
    moves.sort(key=lambda move: len(move.skipped), reverse=True)

    best_move = None

    if max_player:
        best_score = float('-inf')
        compare = lambda score, move_score: move_score > score
    else:
        best_score = float('inf')
        compare = lambda score, move_score: move_score < score

    for move in moves:
        game.move(move.position, move.move, move.skipped, move.queen)

        table = "".join(game.board.board)
        if table in states:
            move_score = states[table]
        else:
            move_score, _ = minimax(depth - 1, states, not max_player, game, alpha, beta)
            states[table] = move_score

        game.undo_move()

        best_score, best_move = get_best_move(best_score, move_score, best_move, move, compare)

        if max_player:
            alpha = max(alpha, best_score)
        else:
            beta = min(beta, best_score)

        if beta <= alpha:
            break

    return best_score, best_move
