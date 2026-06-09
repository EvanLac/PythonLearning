import random
from tkinter import *
from PIL import Image, ImageTk
import os
import sys


tank_heroes = ["Reinhardt", "Zarya", "Wreaking ball", "Winston", "Doomfist", "Ramattra", "D.Va", "Sigma", "Orisa",
               "Junker Queen", "Roadhog"]

dps_heroes = ["Ashe", "Bastion", "Cassidy", "Echo", "Genji", "Hanzo",
              "Junkrat", "Mei", "Pharah", "Reaper", "Sojourn", "Soldier 76", "Sombra",
              "Symmetra", "TorbJorn", "Tracer", "Widowmaker"]

supp_heroes = ["Ana", "Baptiste", "Brigitte", "Kiriko", "Lifeweaver", "Lucio", "Mercy", "Moira", "Zenyatta", "Illari"]

#Tuple of all hero images
hero_images = {
    "Tank": {"Reinhardt": "photos/reinhardt.png",
             "Sigma": "photos/sigma.png",
             "D.Va": "photos/dva.png",
             "Roadhog": "photos/roadhog.png",
             "Zarya": "photos/zarya.png",
             "Orisa": "photos/orisa.png",
             "Doomfist": "photos/doomfist.png",
             "Winston": "photos/winston.png",
             "Wreaking ball": "photos/wreakingball.png",
             "Junker Queen": "photos/junkerqueen.png",
             "Ramattra": "photos/ramattra.png"},

    "Damage": {"Ashe": "photos/ashe.png",
               "Bastion": "photos/bastion.png",
               "Cassidy": "photos/cassidy.png",
               "Echo": "photos/echo.png",
               "Genji": "photos/genji.png",
               "Hanzo": "photos/hanzo.png",
               "Junkrat": "photos/junkrat.png",
               "Mei": "photos/mei.png",
               "Pharah": "photos/pharah.png",
               "Reaper": "photos/Reaper.png",
               "Sojourn": "photos/sojurn.png",
               "Soldier 76": "photos/soldier76.png",
               "Sombra": "photos/sombra.png",
               "Symmetra": "photos/symmetra.png",
               "TorbJorn": "photos/torbjorn.png",
               "Tracer": "photos/tracer.png",
               "Widowmaker": "photos/widowmaker.png"},

    "Support": {"Ana": "photos/ana.png",
                "Baptiste": "photos/baptiste.png",
                "Brigitte": "photos/brigitte.png",
                "Kiriko": "photos/kiriko.png",
                "Lifeweaver": "photos/lifeweaver.png",
                "Lucio": "photos/lucio.png",
                "Mercy": "photos/mercy.png",
                "Moira": "photos/moira.png",
                "Zenyatta": "photos/zenyatta.png",
                "Illari": "photos/illari.png"}



}


#loads the image
def load_image(image_path):
    if hasattr(sys, "_MEIPASS"):
        script_dir = sys._MEIPASS
    else:
        script_dir = os.path.dirname(os.path.abspath(__file__))

    image_abs_path = os.path.join(script_dir, image_path)
    image = Image.open(image_abs_path)
    return ImageTk.PhotoImage(image)


def role_picker():
    print("Available roles: Damage, Tank, Support")
    return input("Pick the role you are playing: ").capitalize()


def tank():
    tank_hero = random.choice(tank_heroes)
    tank_window = Tk()
    tank_window.title("Tank Hero")
    tank_window.geometry("450x500")
    Button(tank_window, text="close",command=tank_window.destroy).pack(side="bottom")

    hero_image = hero_images["Tank"][tank_hero]
    hero_image = load_image(hero_image)

    label = Label(tank_window, image=hero_image)
    label.pack()

    text = Text(tank_window, font=("Arial", 20),
                bg="#5f3fe0")
    text.insert(END, "You have chosen tank!\n"
                     "Your mystery hero is:" + tank_hero)
    text.pack()

    tank_window.mainloop()
    return tank_hero


def damage():
    damage_hero = random.choice(dps_heroes)
    damage_window = Tk()
    damage_window.title("Damage Hero")
    damage_window.geometry("450x500")
    Button(damage_window, text="close", command=damage_window.destroy).pack(side="bottom")

    hero_image = hero_images["Damage"][damage_hero]
    hero_image = load_image(hero_image)

    label = Label(damage_window, image=hero_image)
    label.pack()
    text = Text(damage_window, font=("Comic Sans", 20),
                bg="#5f3fe0")
    text.insert(END, "You have chosen dps!\n"
                     "Your mystery hero is: " + damage_hero)
    text.pack()
    damage_window.mainloop()
    return damage_hero


def support():
    support_hero = random.choice(supp_heroes)
    support_window = Tk()
    support_window.title("Support Hero")
    support_window.geometry("450x500")
    Button(support_window, text="close", command=support_window.destroy).pack(side="bottom")

    hero_image = hero_images["Support"][support_hero]
    hero_image = load_image(hero_image)

    label = Label(support_window, image=hero_image,
                  bg="#5f3fe0",)
    label.pack()

    text = Text(support_window, font=("Arial", 20),
                bg="#5f3fe0")
    text.insert(END, "You have chosen support!\n"
                     "Your mystery hero is:" + support_hero)
    text.pack()
    support_window.mainloop()
    return support_hero

while True:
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

    try_again = input("Would you like to choose again? (yes/nuh uh): ").lower()
    if try_again !="yes":
        break

