#--coding:utf-8 --

import sys
import time
import select

print("                           BIENVENUE DANS TIR SUR RAILS !")


def ask_name():

    print("Quel est ton prénom joueur 1 : ")
    name_p1 = input()
    print("Quel est ton prénom joueur 2 : ")
    name_p2 = input()
    if answer == True:
        print("Enchanté de vous retrouvé", name_p1, name_p2)
        print("Je vous épargne les règles")
        print("")
        print("C'est parti pour le jeu !!!")
    if answer == False:
        t = time.sleep(2)
        print("Je m'appelle π-ton et je serai votre guide pour ce jeu")
        print("Utilises la touche entrée pour passé à la ligne suivante")
        press_enter()
        print("Voici les règles du jeu :")
        press_enter()
        print("L'objectif est de toucher son adversaire en lui tirant dans le dos")
        press_enter()
        print("Pour ce faire,", name_p1, "tu te déplaceras avec les touches suivantes : OKLM")
        press_enter()
        print("Mais tu peux seulement tourner sur les lettres")
        press_enter()
        print("Et tu utiliseras J pour toucher ton adversaire dans le dos")
        press_enter()
        print("Quant à toi,", name_p2, "tu utiliseras les touches ZQSD pour le déplacement et F pour tirer")
        press_enter()
        print("Amusez vous bien !!!")
        press_enter()
        print("Appuie sur entrée pour continuer")
        press_enter()

    return name_p1, name_p2

def press_enter():
    a = input()

def ever_played():
    global answer
    print("Avez vous déja joué à ce jeu ? (Y/N)")
    reply = input().strip().lower()
    if reply in ("y", "yes", "o", "oui"):
        answer = True
    elif reply in ("n", "no", "non"):
        answer = False
    else:
        print(" -> Tu peux uniquement répondre par Y ou N")
        print("")
        return ever_played()
    return answer
    


def isData():
    # recuperation evenement clavier
    return select.select([sys.stdin], [], [], 0) == ([sys.stdin], [], [])




