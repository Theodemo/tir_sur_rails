# Tir sur Rails – Two-Player Terminal Shooter

*[Version française](README.fr.md)*

A two-player arcade game that runs in a terminal, written in pure Python with ANSI escape codes. Each player moves along the corridors of an ASCII arena and must hit the other one **in the back**. First-year programming project at ENIB, semester 2 (2021), made with Maël.

![The arena](docs/img/arena.png)

## Rules

- Both players move all the time. They can only turn at the crossings marked with a letter (`A`, `B`, `C`, `D`), and the corners (`1` to `4`) turn them automatically.
- A shot travels in the direction the shooter is facing. It hits only if it reaches the opponent from behind, that is, when both move in the same direction.
- `Esc` quits the game.

| | Move | Shoot |
|---|---|---|
| Player 1 (blue) | `O` up, `K` left, `L` down, `M` right | `J` |
| Player 2 (yellow) | `Z` up, `Q` left, `S` down, `D` right | `F` |

## Run

Linux or macOS (the game uses `termios` to read the keyboard without blocking). Use a terminal at least 135 columns wide and 45 rows high.

```bash
python3 Main.py
```

The start screen asks the players' names and shows the rules to new players.

## Code structure

The code follows the "abstract data type" style taught in the course: each module handles one kind of object stored in a dictionary.

| Module | Role |
|---|---|
| `Main.py` | game loop: keyboard input, movement, collisions, display |
| `Player.py` | player position, direction and movement |
| `Ball.py` | projectiles |
| `Background.py` | loads the arena from `image.txt` and draws it |
| `Ecrandemarrage.py` | start screen and rules |
| `Animation.py` | ASCII animations |

## Changes made when publishing

- Fixed the "Have you played before?" question, which always answered yes.
- The rules shown on the start screen now match the real keys.

## Credits

Théo de Morais and Maël, ENIB S2 programming project, 2021.
