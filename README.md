# Checkers Bot ♟️

Project for the **Algorithms and Data Structures** course - an implementation of checkers with a graphical interface built in `pygame`, featuring an bot opponent based on the **minimax algorithm with alpha-beta pruning**.

## Contents

- [About the project](#about-the-project)
- [Features](#features)
- [Project structure](#project-structure)
- [How the bot works](#how-the-bot-works)
- [Installation](#installation)
- [Running the game](#running-the-game)
- [Controls](#controls)
- [Known limitations](#known-limitations)
- [Ideas for further development](#ideas-for-further-development)
- [Author](#author)

## About the project

The player (white pieces) plays against the computer (black pieces) under standard checkers rules on an 8x8 board: mandatory jumps when available, multi-jumps with the same piece, and promotion to a king (queen) when a piece reaches the last row.

The board is internally represented as a list of 32 squares (only the dark, playable squares), where:
- `w` / `b` - a regular white/black piece
- `W` / `B` - a king (queen)
- `0` - an empty square

## Features

- 🎮 Graphical interface (pygame) with mouse clicks for selecting and moving pieces
- 🤖 bot opponent (plays the black pieces) - **minimax + alpha-beta pruning**
- 👑 Automatic promotion of pieces to kings
- ⏪ Move undo (reverts the last move, including the bot's)
- 🧠 Caching of already-computed positions (`moves.txt`) so the bot "thinks" faster in future games
- 🏆 Winner detection (including draws when both players are left with a single king each)

## Project structure

```
.
├── main.py           # Main game loop, loading/saving the move cache, calling the bot
├── game.py           # Game class - game state, selection, moves, undo
├── board.py          # Board class - game rules, move/jump generation, position evaluation
├── algorithm.py       # Minimax algorithm with alpha-beta pruning
├── move.py           # Move class (a simple object representing a move)
├── move_stack.py     # Move stack used for the undo functionality
├── draw.py           # Drawing the board, pieces, and available moves
├── constants.py      # Colors, dimensions, image paths
├── images/           # King (crown) icons
├── screenshots/       # Images for the README
├── moves.txt         # Cache of already-evaluated positions (generated/updated automatically)
├── requirements.txt
└── .gitignore
```

## How the bot works

The bot (black pieces) searches the tree of possible moves using the **minimax** algorithm with **alpha-beta pruning** (`algorithm.py`), looking 7 moves ahead. Before each search:

1. All possible moves are generated for every piece belonging to the player whose turn it is; if a mandatory jump is available, it's prioritized by sorting moves by the number of captured pieces.
2. Each position is serialized into a string (by concatenating the state of all 32 squares) and used as a key in the `states` dictionary - if the position has already been evaluated, the result is read from the cache instead of being recomputed (memoization).
3. Once the maximum depth is reached (or the game ends), the position is scored by the `Board.evaluate()` function, which takes into account:
   - the number of pieces and kings on each side
   - kings weighted more heavily than regular pieces
   - control of the center of the board
   - piece exposure (whether a piece can be captured)
   - pieces on the edge and "blocked" (protected) pieces
4. Results are saved to `moves.txt` at the end of the game, so every subsequent game benefits from the knowledge gained in previous ones.

![Checkers gameplay](screenshots/gameplay.png)

## Installation

Python 3.9+ and `pygame` are required.

```bash
git clone <your-repository-url>
cd <repository-name>
python -m venv .venv
source .venv/bin/activate   # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Running the game

```bash
python main.py
```

On startup, `moves.txt` (the cache of previously evaluated positions) is loaded - if the file doesn't exist, the game starts with an empty cache and runs normally, it's just that the bot will be a bit slower in the first few games since it has no precomputed values.

## Controls

| Action | Control |
|---|---|
| Select a piece / make a move | Left mouse click |
| Undo the last move | Right mouse click |
| Deselect | Left click on an empty dark square |

The player always plays the white pieces and moves first; after every white move, the bot automatically plays a move for the black pieces.

## Known limitations

- Bot search at depth 7 can noticeably slow the game down in positions with many possible moves - this is expected for a minimax without additional optimizations (e.g. iterative deepening, a size-limited transposition table).
- `moves.txt` grows over time (it currently holds over 400,000 cached positions and is ~17 MB) since it's never pruned; if the repo is used long-term, consider limiting the cache size or periodically resetting it.
- There's no menu screen, difficulty selection, or option for the player to choose a color - the game always starts the same way.

## Ideas for further development

- Limit/rotate `moves.txt` (e.g. an LRU cache) so it doesn't grow indefinitely
- Add a menu for choosing difficulty (search depth) and player color
- Show a "mandatory jump" indicator and validation requiring the player to take a jump when one is available
- Tests (unit tests for `Board.get_moves`, `evaluate`, etc.)

## Author
Stefan Ilić
- Project made as part of the *Algorithms and Data Structures* course (2nd semester, 2024).
