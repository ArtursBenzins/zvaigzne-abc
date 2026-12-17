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
    {"nosaukums": "Rock Simulator", "žanrs": "Simulator", "vērtējums(1-100)": "94", "statuss": "Released"},
    {"nosaukums": "BlazBlue Centralfiction", "žanrs": "Fighting", "vērtējums(1-100)": "84", "statuss": "Gets updated"},
    {"nosaukums": "Dota 2", "žanrs": "MOBA", "vērtējums(1-100)": "90", "statuss": "Gets updated"},
    {"nosaukums": "Deadlock", "žanrs": "MOBA", "vērtējums(1-100)": "Nav", "statuss": "Unreleased"},
    {"nosaukums": "Resident Evil Requiem", "žanrs": "Horror", "vērtējums(1-100)": "89", "statuss": "Released"},
    {"nosaukums": "Arknights: Endfield", "žanrs": "Automation", "vērtējums(1-100)": "78", "statuss": "Gets updated"},
    {"nosaukums": "Dead Cells", "žanrs": "Roguelike", "vērtējums(1-100)": "89", "statuss": "Released"},
    {"nosaukums": "Phantom Blade Zero", "žanrs": "Action", "vērtējums(1-100)": "88", "statuss": "Released"},
    {"nosaukums": "Ultrakill", "žanrs": "Shooter", "vērtējums(1-100)": "85", "statuss": "Gets updated"},
    {"nosaukums": "Warhammer 40,000: Space Marine 2", "žanrs": "Action", "vērtējums(1-100)": "82", "statuss": "Gets updated"},
    {"nosaukums": "Hearts of Iron IV", "žanrs": "Strategy", "vērtējums(1-100)": "83", "statuss": "Gets updated"},
    {"nosaukums": "Team Fortress 2", "žanrs": "Shooter", "vērtējums(1-100)": "92", "statuss": "Gets updated"},
    {"nosaukums": "Doki Doki Literature Club", "žanrs": "Horror", "vērtējums(1-100)": "85", "statuss": "Released"},
    {"nosaukums": "Katawa Shoujo", "žanrs": "Novel", "vērtējums(1-100)": "90", "statuss": "Released"},
    {"nosaukums": "Red Dead Redemption 2", "žanrs": "Action", "vērtējums(1-100)": "97", "statuss": "Released"},
    {"nosaukums": "God of War: Ragnarok", "žanrs": "RPG", "vērtējums(1-100)": "94", "statuss": "Released"},
    {"nosaukums": "Metal Gear Solid V: The Phantom Pain", "žanrs": "Stealth", "vērtējums(1-100)": "93", "statuss": "Released"},
    {"nosaukums": "Metal Gear Solid 4: Guns of the Patriots", "žanrs": "Stealth", "vērtējums(1-100)": "94", "statuss": "Released"},
    {"nosaukums": "Metal Gear Solid", "žanrs": "Stealth", "vērtējums(1-100)": "94", "statuss": "Released"},
    {"nosaukums": "Guilty Gear Xrd: Rev 2", "žanrs": "Fighting", "vērtējums(1-100)": "86", "statuss": "Released"},
    {"nosaukums": "Stardew Valley", "žanrs": "Simulator", "vērtējums(1-100)": "89", "statuss": "Released"},
    {"nosaukums": "Escape from Tarkov", "žanrs": "Shooter", "vērtējums(1-100)": "73", "statuss": "Gets updated"},
    {"nosaukums": "Ready or Not", "žanrs": "Shooter", "vērtējums(1-100)": "80", "statuss": "Gets updated"},
    {"nosaukums": "Assassin's Creed II", "žanrs": "Action", "vērtējums(1-100)": "90", "statuss": "Released"},
    {"nosaukums": "PRAGMATA", "žanrs": "Action", "vērtējums(1-100)": "85", "statuss": "Released"},
    {"nosaukums": "Devil May Cry 5", "žanrs": "Slasher", "vērtējums(1-100)": "87", "statuss": "Released"},
    {"nosaukums": "Black Myth: Wukong", "žanrs": "Slasher", "vērtējums(1-100)": "81", "statuss": "Released"},
    {"nosaukums": "BlazBlue Entropy Effect", "žanrs": "Slasher", "vērtējums(1-100)": "83", "statuss": "Released"},
    {"nosaukums": "The Witcher 3: Wild Hunt", "žanrs": "Fantasy", "vērtējums(1-100)": "92", "statuss": "Gets updated"},
    {"nosaukums": "FINAL FANTASY VII REMAKE INTERGRADE", "žanrs": "Fantasy", "vērtējums(1-100)": "90", "statuss": "Released"},
    {"nosaukums": "It Takes Two", "žanrs": "Coop", "vērtējums(1-100)": "88", "statuss": "Released"},
    {"nosaukums": "Barotrauma", "žanrs": "Coop", "vērtējums(1-100)": "81", "statuss": "Released"},
    {"nosaukums": "PEAK", "žanrs": "Coop", "vērtējums(1-100)": "82", "statuss": "Released"},
    {"nosaukums": "Monster Hunter Wilds", "žanrs": "Action", "vērtējums(1-100)": "88", "statuss": "Gets updated"},
    {"nosaukums": "Umamusume: Pretty Derby", "žanrs": "Racing", "vērtējums(1-100)": "84", "statuss": "Gets updated"},
    {"nosaukums": "Forza Horizon 6", "žanrs": "Racing", "vērtējums(1-100)": "90", "statuss": "Released"},
    {"nosaukums": "Terraria", "žanrs": "Sandbox", "vērtējums(1-100)": "81", "statuss": "Gets updated"},
    {"nosaukums": "Project Zomboid", "žanrs": "Sandbox", "vērtējums(1-100)": "77", "statuss": "Gets updated"},
    {"nosaukums": "Touhou Luna Nights", "žanrs": "Metroidvania", "vērtējums(1-100)": "79", "statuss": "Released"},
    {"nosaukums": "Touhou Chess", "žanrs": "Strategy", "vērtējums(1-100)": "86", "statuss": "Released"},
    {"nosaukums": "Mewgenics", "žanrs": "Roguelike", "vērtējums(1-100)": "88", "statuss": "Released"},
    {"nosaukums": "Worms Ultimate Mayhem", "žanrs": "Strategy", "vērtējums(1-100)": "59", "statuss": "Released"},
    {"nosaukums": "LEGO Batman: Legacy of the Dark Knight", "žanrs": "Puzzle", "vērtējums(1-100)": "83", "statuss": "Released"},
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

read(list)

print("Žanri: Shooter, RPG, JRPG, Automation, Fighting, Roguelike, Stealth, Souls-Like, Tower Defense, Horror, Novel, Simulator, Bullet Hell, Metroidvania, MOBA, Action, Strategy, Racing, Puzzle, Sandbox, Coop, Fantasy, Slasher")
genre_ievad = str(input("Ievadiet žanru: "))

with open("dati.csv", "r", encoding="utf-8", newline="") as f:
    x = csv.DictReader(f)
    for sort in x:
        if genre_ievad == sort["žanrs"]:
            print(f"Spēle: {sort["nosaukums"]}, Žanrs: {sort["žanrs"]} | Vērtējums: {sort["vērtējums(1-100)"]}, Status: {sort["statuss"]}")

print("Spēles statusi: Released, Gets updated, Unreleased")
status_ievad = str(input("Ievadiet spēles statusu: "))
with open("dati.csv", "r", encoding="utf-8", newline="") as f:
    y = csv.DictReader(f)
    for sort2 in y:
        if status_ievad == sort2["statuss"]:
            print(f"Spēle: {sort2["nosaukums"]}, Žanrs: {sort2["žanrs"]} | Vērtējums: {sort2["vērtējums(1-100)"]}, Status: {sort2["statuss"]}")
