#--coding:utf-8 --

import sys
import os


# le module Player gere le type abstrait de donnee player
# un player est un objet qui se deplace dans le terminal

def create(name, color, direction, x, y, speed):
    # creation du Player
    player = dict()
    player["name"] = name
    player["color"] = color
    player["direction"] = direction
    player["x"] = x
    player["y"] = y
    player["speed"] = speed

    return player


def show(p):
    # on se place a la position du Player dans le terminal
    x = str(int(p["x"]))
    y = str(int(p["y"]))
    txt = "\033[" + y + ";" + x + "H"
    sys.stdout.write(txt)

    # couleur fond noire
    sys.stdout.write("\033[40m")

    # couleur du Player
    c = p["color"]
    txt = "\033[3" + str(c % 7 + 1) + "m"
    sys.stdout.write(txt)

    # affichage du Player
    sys.stdout.write("O\n")


def computeNextPosition(dt, p):
    # Calcul de la position future du Player en fonction du pas de temps
    x = p["x"]
    y = p["y"]
    if p["direction"] == "Haut":
        y = (p["y"] - ((p["speed"] / 2.) * dt))
    elif p["direction"] == "Droite":
        x = (p["x"] + (p["speed"] * dt))
    elif p["direction"] == "Bas":
        y = (p["y"] + ((p["speed"] / 2.) * dt))
    elif p["direction"] == "Gauche":
        x = (p["x"] - (p["speed"] * dt))

    return x, y


def changedirection(p, n):
    p["direction"] = n


def getdirection(player):
    return player["direction"]


def setPosition(p, x, y):
    p["x"] = x
    p["y"] = y


def move(timeStep, player, x, y, n):
    changedirection(player, n)
    x, y = computeNextPosition(timeStep, player)
    setPosition(player, x, y)


def verif_win(ball1, p):
    for e in ball1:
        if e['x'] == p['x'] and e['y'] == p['y'] and e["direction"] == p["direction"]:
            sys.stdout.write("\033[1;1H")
            sys.stdout.write("\033[2J")

    return




