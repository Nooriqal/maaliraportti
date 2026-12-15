import pandas as pd
import random

random.seed(42)

kaupat = {
    "Maalikauppa Espoo": "Uusimaa",
    "Maalikauppa Vantaa": "Uusimaa",
    "Maalikauppa Tampere": "Pirkanmaa",
    "Maalikauppa Turku": "Varsinais-Suomi",
    "Maalikauppa Oulu": "Pohjois-Pohjanmaa",
    "Maalikauppa Rovaniemi": "Lappi",
}
tuotteet = ["Sisämaali", "Ulkomaali"]

rivit = []
for viikko in range(1, 53):
    for kauppa, alue in kaupat.items():
        for tuote in tuotteet:
            myynti = random.randint(10, 40)
            if tuote == "Ulkomaali" and 15 <= viikko <= 24:
                myynti = myynti * 3
            rivit.append({
                "viikko": viikko,
                "kauppa": kauppa,
                "alue": alue,
                "tuote": tuote,
                "myynti": myynti,
            })

taulukko = pd.DataFrame(rivit)
taulukko.to_csv("myyntidata.csv", index=False)

print(taulukko.head(10))
print("Rivejä yhteensä:", len(taulukko))
