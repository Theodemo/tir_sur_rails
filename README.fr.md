# Tir sur Rails – jeu de tir à deux dans le terminal

*[English version](README.md)*

Un jeu d'arcade à deux joueurs qui tourne dans un terminal, écrit en Python pur avec des codes d'échappement ANSI. Chaque joueur se déplace dans les couloirs d'une arène en ASCII et doit toucher l'autre **dans le dos**. Projet de programmation de première année à l'ENIB, semestre 2 (2021), réalisé avec Maël.

![L'arène](docs/img/arena.png)

## Règles

- Les deux joueurs avancent en permanence. Ils ne peuvent tourner qu'aux croisements marqués d'une lettre (`A`, `B`, `C`, `D`), et les coins (`1` à `4`) les font tourner automatiquement.
- Un tir part dans la direction du tireur. Il ne touche que s'il atteint l'adversaire par derrière, c'est-à-dire quand les deux vont dans le même sens.
- `Échap` quitte le jeu.

| | Déplacement | Tir |
|---|---|---|
| Joueur 1 (bleu) | `O` haut, `K` gauche, `L` bas, `M` droite | `J` |
| Joueur 2 (jaune) | `Z` haut, `Q` gauche, `S` bas, `D` droite | `F` |

## Lancer

Linux ou macOS (le jeu utilise `termios` pour lire le clavier sans bloquer). Prendre un terminal d'au moins 135 colonnes sur 45 lignes.

```bash
python3 Main.py
```

L'écran d'accueil demande le nom des joueurs et explique les règles aux nouveaux.

## Organisation du code

Le code suit le style « type abstrait de données » vu en cours : chaque module gère un type d'objet stocké dans un dictionnaire.

| Module | Rôle |
|---|---|
| `Main.py` | boucle de jeu : clavier, déplacements, collisions, affichage |
| `Player.py` | position, direction et déplacement des joueurs |
| `Ball.py` | projectiles |
| `Background.py` | charge l'arène depuis `image.txt` et l'affiche |
| `Ecrandemarrage.py` | écran d'accueil et règles |
| `Animation.py` | animations ASCII |

## Modifications à la publication

- Correction de la question « Avez-vous déjà joué ? », qui répondait toujours oui.
- Les règles de l'écran d'accueil correspondent maintenant aux vraies touches.

## Crédits

Théo de Morais et Maël, projet de programmation S2 de l'ENIB, 2021.
