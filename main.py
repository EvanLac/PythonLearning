#Cs site picker + guns

import random

#list for the maps
map_list = ["Mirage", "Overpass", "Nuke", "Vertigo", "Ancient", "Anubis", "Dust II", "Inferno"]

#dictionary for ct guns
ct_guns = [
{"name": "usp", "cost": 0},
{"name": "P250", "cost": 300},
{"name": "Dual Birettas", "cost": 300},
{"name": "Five SeveN", "cost": 500},
{"name": "Desert Eagle", "cost": 700},
{"name": "Nova", "cost": 1050},
{"name": "UMP", "cost": 1200},
{"name": "MP9", "cost": 1250},
{"name": "MP7", "cost": 1500},
{"name": "Negev", "cost": 1700},
{"name": "SSG 08", "cost": 1700},
{"name": "XM1014", "cost": 2000},
{"name": "Famas", "cost": 2050},
{"name": "P90", "cost": 2350},
{"name": "M4A1-S", "cost": 2900},
{"name": "M4A4", "cost": 3100},
{"name": "AUG", "cost": 3300},
{"name": "AWP", "cost": 4750},
]

t_guns = [
{"name": "Glock-18", "cost": 0},
{"name": "P250", "cost": 300},
{"name": "Dual Birettas", "cost": 300},
{"name": "Tec-9", "cost": 500},
{"name": "Desert Eagle", "cost": 700},
{"name": "Nova", "cost": 1050},
{"name": "Mac 10", "cost": 1050},
{"name": "UMP", "cost": 1200},
{"name": "MP7", "cost": 1500},
{"name": "Negev", "cost": 1700},
{"name": "SSG 08", "cost": 1700},
{"name": "Galil", "cost": 1800},
{"name": "XM1014", "cost": 2000},
{"name": "P90", "cost": 2350},
{"name": "AK-47", "cost": 2700},
{"name": "SG 553", "cost": 3100},
{"name": "AUG", "cost": 3300},
{"name": "AWP", "cost": 4750},


]

teams = ("CT", "T")

def choosen_map():
    print("Here are the available maps: Mirage, Overpass, Nuke, Vertigo, Ancient, Anubis, Dust II, Inferno")
    selected_team = input("\nWhat team are you on? (CT/T): ").upper()
    if selected_team not in teams:
        print("\nInvalid selection. Chose either CT or T.")
        return
    selected_map = input("\nWhat map are you currently on?: ").capitalize()
    if selected_map not in map_list:
        print("Invalid selection. Choose from the available maps.")
        return
    return selected_map,selected_team


map_routes = {
    "Mirage": {
        "CT": ["\nmid window ", "Market ", "CT stairs ", "Jungle "],
        "T": ["\nTop palace ", "Bottom Palace ", "Top Mid ", "Catwalk "],
    },
    "Overpass": {
        "CT": ["\nA main - to park ", "B heaven ", "A Long ", "Bottom A ", "Bottom B - construction"],
        "T": ["\nAlley ", "T stairs to playground ", "Fountain ", "Birthday ", "Lower mid ", "Restroom "],
    },
    "Nuke": {
        "CT": ["\nHeaven ", "B ramp ", "A onto hut ", "Bottom A ", "Bottom A - vent "],
        "T": ["\nOutside to secret ", "Outside to lobby ", "Lobby to B ramp ", "Outside to A garage "],
    },
    "Vertigo": {
        "CT": ["\nTop Mid ", "Mid ", "A elevator", "A heaven ", "Top mid to B", "B catwalk"],
        "T": ["\nMid", "Bottom A ", "Bottom B ", "Mid to B ", "Mid to A"],
    },
    "Inferno": {
        "CT": ["\nMid ", "Banana ", "Winery ", "Pit ", "Ruins ", "Church ", "Church to coffin ", "Apps to window "],
        "T": ["\nMid", "Bottom apps ", "Top apps ", "Banana ", "Second Mid"],
    },
    "Dust II": {
        "CT": ["\nA long ", "Catwalk ", "Mid", "Pit", "A ramp", "A car ", "Back B", "B double door", "B car" , "B closet "],
        "T": ["\nMid", "Upper tunnel ", "Bottom tunnel ", "Mid to catwalk ", "A Long"],
    },

}

def route(selected_map, selected_team):
    routes = map_routes.get(selected_map, {}).get(selected_team, [])
    if routes:
        print(f"{selected_team} routes on {selected_map}: {','.join(routes)}")
    else:
        print(f"No routes available for {selected_team} on {selected_map}")



def gun_recommendation(economy, guns):
    available_guns = [gun["name"] for gun in guns if gun["cost"] <= economy]
    return available_guns

    recommended_guns = [gun["name"] for gun in guns if gun["cost"] <= economy and gun["name"] in recommended_guns]
    return available_guns, recommended_guns

def player_economy():
    selected_map, selected_team = choosen_map()

    available_guns = []
    economy = int(input("\nPlease enter your current economy: $"))

    if selected_team == "CT":
        available_guns = gun_recommendation(economy, ct_guns)
    elif selected_team == "T":
        available_guns = gun_recommendation(economy,t_guns)
    else:
        print("Invalid team selection. Choose either CT ot T")
        return

    if selected_team == "CT":
        recommended_guns = [] # Calculate recommended guns separately
        if "P250" in available_guns:
            recommended_guns.append("P250 (good for round 2 or save)")
        if "Five-SeveN" in available_guns:
            recommended_guns.append("Five-SeveN (good for round 2 or save)")
        if "Nova" in available_guns:
            recommended_guns.append("Nova (good round 2 weapon or force buy)")
        if "MP9" in available_guns:
            recommended_guns.append("MP9 (force buy or low econ or a good mid game weapon)" )
        if "MP7" in available_guns:
            recommended_guns.append("MP7 (same as MP9 only for 2-3k econ)")
        if "M4A1-S" in available_guns:
            recommended_guns.append("M4A1-S (3-4k econ)")
        if "M4A4" in available_guns:
            recommended_guns.append("M4A4 (4k or 5k econ)")
        if "AWP" in available_guns:
            recommended_guns.append("AWP (6-7k econ)")

    if selected_team == "T":
        recommended_guns = [] # Calculate recommended guns separately
        if "P250" in available_guns:
            recommended_guns.append("P250 (good for round 2 or save)")
        if "Five-SeveN" in available_guns:
            recommended_guns.append("Five-SeveN (good for round 2 or save)")
        if "Nova" in available_guns:
            recommended_guns.append("Nova (good round 2 weapon or force buy)")
        if "Mac 10" in available_guns:
            recommended_guns.append("MP9 (force buy or low econ or a good mid game weapon)" )
        if "MP7" in available_guns:
            recommended_guns.append("MP7 (same as MP9 only for 2-3k econ)")
        if "Galil" in available_guns:
            recommended_guns.append("Galil(If you have econ but its too risky to buy an AK-47 around 2-3k)")
        if "AK-47" in available_guns:
            recommended_guns.append("AK-47 (3-4k econ)")
        if "AWP" in available_guns:
            recommended_guns.append("AWP (6-7k econ)")

    route(selected_map,selected_team)


    if not recommended_guns:
        print("You can't afford your guns with your current economy.")

    else:
        print(f"Recommended guns for {selected_team}: {','.join(recommended_guns)}")


if __name__ == "__main__":
    player_economy()

    input("\nPress Enter to exit")