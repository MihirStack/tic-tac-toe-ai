# Tic Tac Toe AI — Smart Game Studio

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![CustomTkinter](https://img.shields.io/badge/CustomTkinter-6.x-3454D1)
![Tests](https://img.shields.io/badge/Tests-Pytest-0A9EDC?logo=pytest&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D4?logo=windows&logoColor=white)

A desktop Tic-Tac-Toe game built with Python and CustomTkinter. Play as X against an AI that plays O, searches future moves with Minimax, and uses Alpha-Beta Pruning to skip branches that cannot change its decision.

This project was developed to practise practical AI and Python software design: it separates board rules, AI decisions, score persistence, and the desktop interface, and includes automated tests for the game and search algorithm.

## Screenshots

Screenshots of the running desktop application are stored in `docs/screenshots/`.

### Main interface — Dark theme

![Main game interface in the Dark theme](docs/screenshots/main-interface.png)

### Light theme

![Game interface in the Light theme](docs/screenshots/light-theme.png)

### Midnight theme

![Game interface in the Midnight theme](docs/screenshots/midnight-theme.png)

### Difficulty selection

![Difficulty menu showing Easy, Medium, and Unbeatable](docs/screenshots/difficulty-selection.png)

### Game in progress

![Tic-Tac-Toe game in progress](docs/screenshots/game-in-progress.png)

### Match result and winning cells

![Completed match with winning cells highlighted](docs/screenshots/game-result.png)

### Scoreboard and recent history

![Scoreboard and recent match history](docs/screenshots/scoreboard-history.png)

The Settings popup is not part of the current application, so there is no Settings screenshot to capture.

## Features

- Human-versus-AI play on a 3×3 board. X moves first; the AI plays O.
- Horizontal, vertical, and diagonal win detection, plus draw detection.
- Legal-move validation, protection against occupied cells, and no moves after a match ends.
- Minimax with Alpha-Beta Pruning and depth-aware win/loss scoring.
- Easy, Medium, and Unbeatable AI modes.
- Highlighting for the winning cells.
- New Game and Restart controls.
- Score tiles for human wins, AI wins, draws, and total matches.
- Recent match history and local JSON persistence.
- Dark, Light, and Midnight themes.
- Optional Windows system beep effects.
- Resizing support, equal board cells, and hover feedback on interactive controls.

## Technology

| Technology | Use |
| --- | --- |
| Python 3.9+ | Application language; `str.removeprefix` requires Python 3.9 or newer |
| CustomTkinter 6.x | Desktop interface |
| Minimax | AI game-tree search implemented in the project |
| Alpha-Beta Pruning | Reduces Minimax search work without changing its result |
| JSON | Local scoreboard and recent match history |
| Pytest 8.x or 9.x | Automated tests |

The dependency ranges are declared in `requirements.txt`: `customtkinter>=6.0,<7` and `pytest>=8.0,<10`. No external AI service, pretrained model, or game engine is used.

## Project structure

```text
.
├── data/
│   └── .gitkeep
├── docs/
│   └── screenshots/
│       ├── difficulty-selection.png
│       ├── game-in-progress.png
│       ├── game-result.png
│       ├── light-theme.png
│       ├── main-interface.png
│       ├── midnight-theme.png
│       └── scoreboard-history.png
├── game/
│   ├── __init__.py
│   ├── ai_player.py
│   ├── board.py
│   ├── game_logic.py
│   ├── minimax.py
│   └── score_manager.py
├── tests/
│   ├── __init__.py
│   ├── test_board.py
│   ├── test_game_logic.py
│   ├── test_minimax.py
│   ├── test_score_manager.py
│   └── test_ui_components.py
├── ui/
│   ├── __init__.py
│   ├── app.py
│   ├── components.py
│   └── theme.py
├── .gitignore
├── main.py
├── pytest.ini
├── README.md
└── requirements.txt
```

`data/scores.json` is created when the first completed match is recorded. It is ignored by Git so local scoreboard data is not published with the source. `pytest.ini` disables pytest’s cache provider to avoid cache-path warnings on Windows.

### Module responsibilities

- `game/board.py` stores the nine cells, lists legal moves, and validates placements.
- `game/game_logic.py` manages turns, wins, draws, and resetting a match.
- `game/minimax.py` evaluates terminal boards, searches moves, and applies Alpha-Beta Pruning.
- `game/ai_player.py` selects a move according to the chosen difficulty policy.
- `game/score_manager.py` loads and saves scoreboard totals and recent results as JSON.
- `ui/app.py` builds the CustomTkinter window and connects controls to the game, AI, and score manager.
- `ui/components.py` creates labels and converts common font-weight names to Tk-supported values.
- `ui/theme.py` defines colors for Dark, Light, and Midnight themes.
- `main.py` starts the desktop application.
- `tests/` checks the board, game rules, AI, persistence, and UI font-weight conversion.

## Installation on Windows

Install Python 3.9 or newer with Tcl/Tk support enabled. The GUI needs Tcl/Tk to create its main window.

Clone the repository after replacing the placeholders with your actual GitHub account and repository name:

```powershell
git clone https://github.com/YOUR_USERNAME/tic-tac-toe-ai.git
cd tic-tac-toe-ai
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell blocks virtual-environment activation, allow scripts for the current terminal session and retry:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

## Run the application

With the virtual environment active, run:

```powershell
python main.py
```

The Smart Game Studio window opens with a new match. Choose a difficulty and click an empty board cell to make the first X move.

## How to play

1. Launch the application with `python main.py`.
2. Choose Easy, Medium, or Unbeatable from the difficulty menu.
3. You play X and make the first move by clicking an empty cell.
4. The AI responds as O.
5. Continue until a player completes a winning line or the board is full.
6. Read the result and updated scoreboard in the information panel.
7. Use New Game or Restart to clear the board and play again.

### Controls

| Control | Action |
| --- | --- |
| Difficulty menu | Select Easy, Medium, or Unbeatable. Changing difficulty during a match starts a fresh board. |
| Theme menu | Switch between Dark, Light, and Midnight. |
| Sound switch | Toggle Windows system beep effects. |
| New Game | Start a fresh board. |
| Restart | Reset the current board. |
| Reset Scores | Confirm to clear all score totals and recent history. |
| Board cells | Place X in an empty cell when it is your turn. |

There is no Settings popup in the current version; sound is controlled from the main window.

## How the AI works

### Minimax

Minimax looks ahead through possible moves until it reaches a terminal position: an X win, an O win, or a draw. The AI is O and tries to maximize the score. It models the human as X and assumes X will minimize that same score.

- O win: positive score (`10 - depth`).
- X win: negative score (`depth - 10`).
- Draw: zero.

Depth-aware scoring makes O prefer an earlier win and delay a loss for as long as possible.

For example, if O has two marks in a row and the third cell is open, the search evaluates placing O there as an immediate win. For each other candidate move, it also considers the human’s possible replies. O chooses the move with the best outcome it can guarantee against those replies.

### Alpha-Beta Pruning

Alpha is the best score the maximizing player O has found so far. Beta is the best score the minimizing player X has found so far. When a branch can no longer improve the choice already available, the algorithm stops searching that branch.

Pruning reduces the number of board positions examined. It does not change the Minimax result; the tests compare the pruned search with an unpruned reference on sample positions.

## Difficulty levels

| Mode | Move policy |
| --- | --- |
| Easy | Chooses a random legal move 75% of the time; otherwise chooses the Minimax move. |
| Medium | Chooses a random legal move 25% of the time; otherwise chooses the Minimax move. |
| Unbeatable | Always chooses the Minimax move. Tests explore all legal human move sequences and verify that this mode never loses. |

The Minimax implementation remains optimal in all modes. Easy and Medium add randomness in the separate AI player policy.

## Score data and persistence

The scoreboard is stored in `data/scores.json`, relative to the project’s current working directory. Each completed match increments one of `human_wins`, `ai_wins`, or `draws`, and adds a history entry containing the result, difficulty, move count, and date. The history is limited to the 20 most recent entries.

Missing or unreadable JSON starts with empty scores and history. Invalid score values reset the loaded data safely; malformed history entries are ignored. A valid scoreboard file is written when a match is recorded or scores are reset.

## Tests

Run the tests from the project root with the virtual environment active:

```powershell
python -m pytest -v
```

The suite covers board initialization and moves, all eight winning lines, draws, game-over protection, reset behavior, AI winning and blocking moves, alpha-beta equivalence, difficulty policies, exhaustive Unbeatable play, JSON persistence, missing and corrupted data, and UI font-weight normalization. Pytest’s cache provider is disabled in `pytest.ini`.

## Project goals and learning outcomes

This project demonstrates Python programming, object-oriented game-state management, separation of concerns, Minimax search, Alpha-Beta Pruning, desktop GUI development, automated testing, and persistent JSON storage.

## Possible future improvements

These are ideas, not current features:

- Configurable board sizes and additional game variants.
- Local multiplayer or online multiplayer.
- Other AI algorithms and difficulty strategies.
- Move-history visualization or match replay.
- Expanded sound effects and animation.
