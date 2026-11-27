#--coding:utf-8 --

import sys
import os


# le module Player gere le type abstrait de donnee player
# un player est un objet qui se deplace dans le terminal


def create(p, color, speed):
    # creation du Player
    b = dict()
    b["color"] = color
    b["direction"] = p["direction"]
    b["x"] = p["x"]
    b["y"] = p["y"]
    b["speed"] = speed
    b["on/off"] = True

    return b


def compute_pos_ball(dt, b):

    x = b["x"]
    y = b["y"]
    if b["direction"] == "Haut":
        y = (b["y"] - ((b["speed"] / 2.) * dt))
    elif b["direction"] == "Droite":
        x = (b["x"] + (b["speed"] * dt))
    elif b["direction"] == "Bas":
        y = (b["y"] + ((b["speed"] / 2.) * dt))
    elif b["direction"] == "Gauche":
        x = (b["x"] - (b["speed"] * dt))

    return x, y



def show(b):

    # on se place a la position du Player dans le terminal
    x = str(int(b["x"]))
    y = str(int(b["y"]))
    txt = "\033[" + y + ";" + x + "H"
    sys.stdout.write(txt)

    # couleur fond noire
    sys.stdout.write("\033[40m")

    # couleur du Player
    c = b["color"]
    txt = "\033[3" + str(c % 7 + 1) + "m"
    sys.stdout.write(txt)

    # affichage du Player
    sys.stdout.write("*\n")


def setPosition(b, x, y):
    b["x"] = x
    b["y"] = y


