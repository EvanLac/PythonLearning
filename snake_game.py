import random
import string
from tkinter import *
import py2exe

tank_heroes = ["Reinhardt", "Zarya","Wreaking ball", "Winston","Doomfist","Ramattra","D.Va","Sigma","Orisa","Junker Queen","Roadhog"]
dps_heroes = ["Ashe", "Bastion", "Cassidy", "Echo", "Genji", "Hanzo",
              "Junkrat", "Mei", "Pharah", "Reaper", "Sojourn", "Soldier 76", "Sombra",
              "Symmetra", "TorbJorn", "Tracer", "Widowmaker"]
supp_heroes = ["Ana", "Baptiste", "Brigitte", "Kiriko", "Lifeweaver", "Lucio", "Mercy", "Moira", "Zenyatta"]


def role_picker():
    print("Available roles: Damage, Tank, Support")
    return input("Pick the role you are playing: ").capitalize()



def tank():
    return random.choice(tank_heroes)


def damage():
    return random.choice(dps_heroes)

def support():
    return random.choice(supp_heroes)

pick_role = role_picker()
if pick_role == "Tank":
    chosen_hero = tank()
    print("You have chosen Tank! ")
    print("your mystery tank is:", chosen_hero)
elif pick_role == "Damage":
    chosen_hero = damage()
    print("You have chosen Damage!")
    print("your mystery damage hero is:", chosen_hero)
elif pick_role == "Support":
    chosen_hero = support()
    print("You have chosen Support!")
    print("your mystery support is:", chosen_hero)
else:
    print("Invalid role")









