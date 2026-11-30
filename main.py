import csv
def ieladet_pasutijumus(fails):
    with open(fails, "r", encoding="utf-8", newline="") as f:
        lasitajs = csv.DictReader(f)
        for sort in lasitajs:
            Daudzums = int(sort["Daudzums"])
            Cena = float(sort["Cena"])
            print(f'Daudzums: {Daudzums}, Cena: {Cena}')

ieladet_pasutijumus("pasutijums.csv")