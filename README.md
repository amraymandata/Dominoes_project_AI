<div align="center">

<img src="assets/banner.svg" alt="Dominoes AI banner" width="100%"/>

# 🁣 Dominoes AI

**A two-player Domino game in Python (Tkinter) where you play against a heuristic-driven AI opponent.**

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![GUI](https://img.shields.io/badge/GUI-Tkinter-2E7D32)
![AI](https://img.shields.io/badge/AI-Heuristic%20Evaluation-orange)
![Status](https://img.shields.io/badge/Status-Active-brightgreen)

</div>

---

## 📖 Table of Contents
- [Overview](#-overview)
- [Screenshots](#-screenshots)
- [Features](#-features)
- [Game Rules](#-game-rules)
- [How the AI Thinks](#-how-the-ai-thinks)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [How to Play](#-how-to-play)
- [Future Improvements](#-future-improvements)

## 🎯 Overview

**Dominoes AI** is a university AI project implementing the classic double-six domino game (28 tiles). A human player faces a computer opponent that evaluates every legal move using a custom scoring heuristic that balances points, future flexibility, and the risk of leaving the opponent an easy reply.

## 🖼 Screenshots

<div align="center">
<img src="assets/gameplay.svg" alt="Gameplay screenshot" width="85%"/>
<p><i>Main game board: chain in the middle, your hand at the bottom, hidden opponent tiles on top.</i></p>
</div>

## ✨ Features

- 🎮 Full graphical interface built with **Tkinter** (tiles drawn with real pips)
- 🤖 Computer opponent with a **heuristic move evaluator**
- 🃏 Standard 28-tile double-six set, 7 tiles dealt per player
- 📥 Automatic drawing from the bank when no legal move exists
- 🏆 Multi-round match, first to **101 points** wins
- 🔁 Automatic round restart and blocked-game detection

## 📜 Game Rules

1. Each player gets **7 tiles**; the rest form the **bank**.
2. Players alternate placing a tile whose end matches either end of the chain (left or right).
3. If you can't play, you **draw** from the bank until you can. If the bank is empty and nobody can move, the round is **blocked**.
4. A round ends when a player empties their hand, or when the game is blocked (lowest hand total wins).
5. The winner scores the **pip total of the opponent's remaining tiles**.
6. The first player to reach **101 points** wins the match.

## 🧠 How the AI Thinks

For each legal `(tile, side)` pair, [ai.py](ai.py) computes:

```
score = (points × 2) + (future_moves × 4) − (opponent_risk × 1.5)
```

| Term | Meaning |
|------|---------|
| `points` | Pip sum of the tile played (get rid of heavy tiles) |
| `future_moves` | How many remaining tiles in hand can still be played after this move |
| `opponent_risk` | Count of **unseen** tiles that match the new open ends (cards the opponent might hold) |

```mermaid
flowchart LR
    A[Get legal moves] --> B{Any moves?}
    B -- No --> C[Draw from bank / pass]
    B -- Yes --> D[Evaluate each move]
    D --> E[Score = points + flexibility - risk]
    E --> F[Pick highest score]
    F --> G[Flip tile if needed & place]
```

## 🗂 Project Structure

```
Dominoes_project_AI/
├── main.py      # Entry point – launches the GUI
├── gui.py       # Tkinter interface (DominoGUI)
├── game.py      # Game engine: rounds, scoring, drawing, turns
├── ai.py        # DominoAI: legal moves + heuristic evaluation
├── domino.py    # Domino tile & Border (chain) classes
├── player.py    # Player model (hand, score, human/computer)
└── assets/      # README images
```

```mermaid
classDiagram
    class DominoGUI
    class Game
    class DominoAI
    class Player
    class Domino
    class Border
    DominoGUI --> Game
    Game --> DominoAI
    Game --> Player
    Game --> Border
    Player --> Domino
    Border --> Domino
```

## 🚀 Getting Started

**Requirements:** Python 3.8+ (Tkinter ships with the standard installer; no extra packages needed).

```bash
# 1. Clone the repository
git clone <your-repo-url>
cd Dominoes_project_AI

# 2. Run the game
python main.py
```

## 🕹 How to Play

1. Launch the game with `python main.py`.
2. Click a tile in your hand to select it.
3. Choose **Left** or **Right** to place it on the chain.
4. If you have no playable tile, tiles are drawn automatically.
5. The computer replies instantly – first to **101** wins!

## 🔮 Future Improvements

- Minimax / Alpha-Beta or Monte-Carlo search AI
- Difficulty levels
- Sound effects and animations
- Online multiplayer

---

<div align="center">
Made with ❤️ for the AI course · Feel free to ⭐ the repo!
</div>

