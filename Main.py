#--coding:utf-8 --

# modules externes
import sys
import os
import time
import select
import tty
import termios
import random

# mes modules
import Player
import Background
import Ball
import Ecrandemarrage
import Animation

# interaction clavier
old_settings = termios.tcgetattr(sys.stdin)

# donnee du jeu
player1 = None
player2 = None
player1Name = None
player2Name = None
background = None
timeStep = None
animation = None
ball1 = None
ball2 = None


def init():
    global player1, player2, player1Name, player2Name, background, timeStep, animation, ball1, ball2

    # initialisation de la partie

    timeStep = 0.16

    # creation des elements du jeu
    player1 = Player.create(name=player1Name,
                            color=3,
                            direction="Haut",
                            x=25,
                            y=11,
                            speed=8)
    player2 = Player.create(name=player2Name,
                            color=2,
                            direction="Bas",
                            x=129,
                            y=34,
                            speed=8)
    ball1 = []
    ball2 = []

    background = Background.create("image.txt")

    # interaction clavier
    tty.setcbreak(sys.stdin.fileno())

    # effacer la console
    sys.stdout.write("\033[1;1H")
    sys.stdout.write("\033[2J")


def move(player, ball, toucheHaut, toucheBas, toucheDroite, toucheGauche):
    global timeStep
    # deplacement du Player
    x, y = Player.computeNextPosition(timeStep, player)

    if (Background.getChar(background, int(x), int(y)) == '1'):
        move3(player, "Haut", "Gauche", "Droite", "Bas")

    elif (Background.getChar(background, int(x), int(y)) == '2'):
        move3(player, "Haut", "Droite", "Gauche", "Bas")

    elif (Background.getChar(background, int(x), int(y)) == '3'):
        move3(player, "Bas", "Droite", "Gauche", "Haut")

    elif (Background.getChar(background, int(x), int(y)) == '4'):
        move3(player, "Bas", "Gauche", "Droite", "Haut")

    elif (Background.getChar(background, int(x), int(y)) == 'A'):
        move2(player, x, y, "Droite", "Gauche", "Bas", "Haut", toucheDroite, toucheGauche, toucheBas)

    elif (Background.getChar(background, int(x), int(y)) == 'B'):
        move2(player, x, y, "Haut", "Bas", "Droite", "Gauche", toucheHaut, toucheBas, toucheDroite)

    elif (Background.getChar(background, int(x), int(y)) == 'C'):
        move2(player, x, y, "Haut", "Bas", "Gauche", "Droite", toucheHaut, toucheBas, toucheGauche)

    elif (Background.getChar(background, int(x), int(y)) == 'D'):
        move2(player, x, y, "Droite", "Gauche", "Haut", "Bas", toucheDroite, toucheGauche, toucheHaut)

    elif (Background.getChar(background, int(x), int(y)) == ' '):
        Player.setPosition(player, x, y)

    for e in ball:
        if e['on/off']:
            xb, yb = Ball.compute_pos_ball(timeStep, e)
            Ball.setPosition(e, xb, yb)

            if xb > len(background["map"][1])-1 or xb < 24 or yb < 2 or yb > len(background["map"])-1:
                e['on/off'] = False
                del e

            elif Background.getChar(background, int(xb), int(yb)) in ['|', '‾']:
                e['on/off'] = False
                del e


def move2(player, x, y, direction1, direction2, direction3, direction4, touche1, touche2, touche3):
    global timeStep

    x, y = Player.computeNextPosition(timeStep, player)
    Player.setPosition(player, x, y)

    if isData():
        c = sys.stdin.read(1)
        if Player.getdirection(player) == direction1 or Player.getdirection(player) == direction2:
            if c == touche3:
                n = direction3
                Player.move(timeStep, player, x, y, n)
            else:
                x, y = Player.computeNextPosition(timeStep, player)
                Player.setPosition(player, x, y)

        if Player.getdirection(player) == direction4:
            r = random.randint(1, 2)
            if c == touche1:
                n = direction1
                Player.move(timeStep, player, x, y, n)
            elif c == touche2:
                n = direction2
                Player.move(timeStep, player, x, y, n)
            elif r == 1:
                n = direction1
                Player.move(timeStep, player, x, y, n)
            elif r == 2:
                n = direction2
                Player.move(timeStep, player, x, y, n)


def move3(player, direction1, direction2, touche1, touche2):
    global timeStep
    x, y = Player.computeNextPosition(timeStep, player)
    Player.setPosition(player, x, y)

    if Player.getdirection(player) == direction1:
        n = touche1
        Player.move(timeStep, player, x, y, n)

    if Player.getdirection(player) == direction2:
        n = touche2
        Player.move(timeStep, player, x, y, n)


def interact():
    global player1, background, timeStep, ball1, player2, ball2
    # gestion des evenement clavier

    # si une touche est appuyé
    if isData():
        c = sys.stdin.read(1)
        if c == '\x1b':  # x1b is ESC
            quitGame()

        if c == "j":
            x = Ball.create(player1, 3, 16)
            ball1.append(x)

        if c == "f":
            x = Ball.create(player2, 3, 16)
            ball2.append(x)


def isData():
    # recuperation evenement clavier
    return select.select([sys.stdin], [], [], 0) == ([sys.stdin], [], [])


def show():
    global background, player1, player2, timeStep, ball1, ball2

    # rafraichissement de l'affichage

    # effacer la console
    # sys.stdout.write("\033[1;1H")
    # sys.stdout.write("\033[2J")

    # affichage des different element
    Background.show(background)
    Player.show(player1)
    Player.show(player2)

    for e in ball1:
        if e['on/off']:
            Ball.show(e)

    for e in ball2:
        if e['on/off']:
            Ball.show(e)

    # restoration couleur
    sys.stdout.write("\033[37m")
    sys.stdout.write("\033[40m")

    # deplacement curseur
    sys.stdout.write("\033[1;1H\n")


def verif_win(ball1, p):
    for e in ball1:
        if e['x'] == p['x'] and e['y'] == p['y'] and e["direction"] == p["direction"]:
            sys.stdout.write("\033[1;1H")
            sys.stdout.write("\033[2J")
            begin()

    return


def run():
    global timeStep, player1, player2, ball1, ball2

    # Boucle de simulation
    while 1:
        interact()
        move(player1, ball1, 'o', 'l', 'm', 'k')
        move(player2, ball2, 'z', 's', 'd', 'q')
        verif_win(ball1, player2)
        verif_win(ball2, player1)
        show()
        time.sleep(timeStep)


def quitGame():
    # restoration parametres terminal
    global old_settings

    # couleur white
    sys.stdout.write("\033[37m")
    sys.stdout.write("\033[40m")

    termios.tcsetattr(sys.stdin, termios.TCSADRAIN, old_settings)
    sys.exit()


def begin():
    Ecrandemarrage.ever_played()
    player1Name, player2Name = Ecrandemarrage.ask_name()
    init()
    run()


begin()
