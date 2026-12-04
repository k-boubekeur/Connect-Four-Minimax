# Connect Four - Artificial Intelligence

## Project Description

This project is a Connect Four game developed in Python using Tkinter.

It offers three game modes: Human vs Human, Human vs Minimax, and Human vs Alpha-Beta.

The project implements two Artificial Intelligence search approaches to choose the best moves.

## Game Modes

- **Human vs Human:** Two players play against each other.
- **Human vs Minimax:** A human player competes against an AI using the Minimax algorithm.
- **Human vs Alpha-Beta:** A human player competes against an AI using Minimax with Alpha-Beta Pruning.

## Features

- Interactive graphical interface using Tkinter.
- 6x7 game board.
- Three game modes.
- Automatic win detection.
- Draw detection.
- AI opponent.
- Heuristic board evaluation.
- Minimax algorithm.
- Alpha-Beta Pruning.

## Artificial Intelligence Algorithms

### 1. Minimax Algorithm

The Minimax algorithm explores possible moves to select the best decision for the AI.

- The AI (Player 2) maximizes the score.
- The human player (Player 1) minimizes the score.
- The search depth is 3.

### 2. Alpha-Beta Pruning

Alpha-Beta Pruning improves the Minimax search by eliminating branches that cannot influence the final decision.

It uses two values:

- **Alpha:** The best value found by the maximizing player.
- **Beta:** The best value found by the minimizing player.

The search stops exploring a branch when `beta <= alpha`.

### 3. Heuristic Evaluation

The evaluation function considers:

- Groups of four consecutive cells.
- Three AI pieces and one empty cell.
- Two AI pieces and two empty cells.
- Threats created by the human player.
- A bonus for occupying the center column.

## Technologies Used

- Python
- Tkinter
- Minimax
- Alpha-Beta Pruning

## How to Run

1. Install Python.
2. Clone this repository.
3. Open the project folder.
4. Run:
python projet2final.py

## Academic Project

This project was developed as part of an Artificial Intelligence course to explore game-tree search algorithms and heuristic evaluation.

## Author

Created by Boubekeur Khadidja Hadil
