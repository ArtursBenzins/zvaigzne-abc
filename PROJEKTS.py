import csv

headings = ["nosaukums", "žanrs", "vērtējums(1-100)", "statuss"]

games = [
    {"nosaukums": "Strike Force Heroes", "žanrs": "Shooter", "vērtējums(1-100)": "76", "statuss": "Released"},
    {"nosaukums": "Baldur's Gate 3", "žanrs": "RPG", "vērtējums(1-100)": "98", "statuss": "Released"},
    {"nosaukums": "Persona 4 Revival", "žanrs": "JRPG", "vērtējums(1-100)": "Nav", "statuss": "Unreleased"},
    {"nosaukums": "Factorio", "žanrs": "Automation", "vērtējums(1-100)": "97", "statuss": "Released"},
    {"nosaukums": "Helldivers 2", "žanrs": "Shooter", "vērtējums(1-100)": "82", "statuss": "Gets updated"},
    {"nosaukums": "Guilty Gear Strive", "žanrs": "Fighting", "vērtējums(1-100)": "87", "statuss": "Gets updated"},
    {"nosaukums": "Slay the Spire II", "žanrs": "Roguelike", "vērtējums(1-100)": "65", "statuss": "Gets updated"},
    {"nosaukums": "Metal Gear Solid Delta: Snake Eater", "žanrs": "Stealth", "vērtējums(1-100)": "85", "statuss": "Released"},
    {"nosaukums": "Elden Ring", "žanrs": "Souls-Like", "vērtējums(1-100)": "96", "statuss": "Released"},
    {"nosaukums": "Pixel Gun 3D", "žanrs": "Shooter", "vērtējums(1-100)": "67", "statuss": "Gets updated"},
    {"nosaukums": "Arknights", "žanrs": "Tower Defense", "vērtējums(1-100)": "81", "statuss": "Gets updated"},
    {"nosaukums": "Secret Neighbor", "žanrs": "Horror", "vērtējums(1-100)": "86", "statuss": "Released"},
    {"nosaukums": "Kingdom Rush Vengeance", "žanrs": "Tower Defense", "vērtējums(1-100)": "88", "statuss": "Released"},
    {"nosaukums": "Persona 5 Royal", "žanrs": "JRPG", "vērtējums(1-100)": "95", "statuss": "Released"},
    {"nosaukums": "Metaphor: ReFantazio", "žanrs": "JRPG", "vērtējums(1-100)": "94", "statuss": "Released"},
    {"nosaukums": "AI LIMIT", "žanrs": "Souls-Like", "vērtējums(1-100)": "67", "statuss": "Released"},
    {"nosaukums": "DOOM Eternal", "žanrs": "Shooter", "vērtējums(1-100)": "88", "statuss": "Released"},
    {"nosaukums": "Deep Rock Galactic", "žanrs": "Shooter", "vērtējums(1-100)": "85", "statuss": "Gets updated"},
    {"nosaukums": "Wonderful Everyday Down the Rabbit-Hole", "žanrs": "Novel", "vērtējums(1-100)": "92", "statuss": "Released"},
    {"nosaukums": "Euro Truck Simulator 2", "žanrs": "Simulator", "vērtējums(1-100)": "79", "statuss": "Released"},
    {"nosaukums": "Touhou Koumakyou: New Classic - The Embodiment of Scarlet Devil", "žanrs": "Bullet Hell", "vērtējums(1-100)": "88", "statuss": "Released"},
    {"nosaukums": "Hollow Knight", "žanrs": "Metroidvania", "vērtējums(1-100)": "90", "statuss": "Released"},
    {"nosaukums": "Hollow Knight: Silksong", "žanrs": "Metroidvania", "vērtējums(1-100)": "90", "statuss": "Gets updated"},
    {"nosaukums": "Divinity: Original Sin II", "žanrs": "RPG", "vērtējums(1-100)": "93", "statuss": "Released"},
    {"nosaukums": "Everlasting Summer", "žanrs": "Novel", "vērtējums(1-100)": "94", "statuss": "Released"},
    {"nosaukums": "Dishonored", "žanrs": "Stealth", "vērtējums(1-100)": "88", "statuss": "Released"},
    {"nosaukums": "Dark Souls III", "žanrs": "Souls-Like", "vērtējums(1-100)": "89", "statuss": "Released"},
    {"nosaukums": "Persona 6", "žanrs": "JRPG", "vērtējums(1-100)": "Nav", "statuss": "Unreleased"},
    {"nosaukums": "Naruto Shippuden: Ultimate Ninja Storm 4", "žanrs": "Fighting", "vērtējums(1-100)": "79", "statuss": "Released"},
    {"nosaukums": "Satisfactory", "žanrs": "Automation", "vērtējums(1-100)": "91", "statuss": "Gets updated"},
    {"nosaukums": "Rock Simulator", "žanrs": "Simulator", "vērtējums(1-100)": "94", "statuss": "Released"}
]

def write(dati): 
    with open("dati.csv", "w", encoding="utf-8", newline="") as f:
        rakstitajs = csv.DictWriter(f, fieldnames=headings)
        rakstitajs.writeheader()
        rakstitajs.writerows(games)

write(list)

def read(dati):
    with open("dati.csv", "r", encoding="utf-8", newline="") as f:
        lasitajs = csv.DictReader(f)
        for sort in lasitajs:
            vertejums = int(sort["vērtējums(1-100)"])

read(list)