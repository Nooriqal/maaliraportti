# Maalien myyntiraportti

Demoprojekti, jossa tein maalitoimittajalle datapalvelun myynnin seurantaan.
**Kaikki data on keksittyä.**

## Tarve

Maalitoimittaja myy sisä- ja ulkomaaleja kuudessa kaupassa ympäri Suomen.
Toimittaja haluaa tietää:
- missä kaupoissa ja millä alueilla maalit myyvät parhaiten
- milloin ulkomaalien kevätsesonki alkaa ja loppuu
- voiko dataan luottaa

## Vaatimukset

| # | Vaatimus |
|---|----------|
| V1 | Käyttäjä näkee myynnin viikoittain käyränä |
| V2 | Käyttäjä voi rajata myyntiä alueen, tuotteen ja viikkojen mukaan |
| V3 | Käyttäjä näkee kaupat järjestettynä myynnin mukaan |
| V4 | Käyttäjä voi kysyä datalta valmiita kysymyksiä ja saa vastauksen |
| V5 | Datan laatu tarkistetaan automaattisesti, ja virheet näytetään |

## Prosessi

```mermaid
flowchart LR
    A[Asiakas ostaa maalin kaupassa] --> B[Myyntitieto tallentuu]
    B --> C[Data kerätään CSV-tiedostoon]
    C --> D[Tarkistukset]
    D --> E[Raportti]
    E --> F[Toimittaja tekee päätöksiä]
```

## Testitapaukset

| # | Testi | Odotettu tulos | Tulos |
|---|-------|----------------|-------|
| T1 | Valitaan alueeksi vain Lappi | Taulukossa näkyy vain Maalikauppa Rovaniemi | OK |
| T2 | Valitaan tuotteeksi Ulkomaali | Käyrässä näkyy nousu viikoilla 15–24 | OK |
| T3 | Muutetaan yhden rivin myynniksi -5 | Tarkistus "Negatiivinen myynti" näyttää virheen | OK |
| T4 | Verrataan käyrän ja taulukon summia | Summat ovat samat | OK |
| T5 | Kysytään "Paljonko ulkomaalin myynti kasvaa keväällä?" | Vastaus on noin 3-kertainen | OK (3,2) |
| T6 | Poistetaan kaikki alueet valinnoista | Sovellus ei kaadu, vaan kertoo, ettei dataa löydy | OK |

## Datan tarkistukset

Sovellus tarkistaa automaattisesti:
1. Onko rivejä oikea määrä
2. Puuttuuko arvoja
3. Onko myynti negatiivista
4. Onko jokaisella kaupalla kaikki 52 viikkoa
5. Täsmäävätkö raportin luvut keskenään

## Työkalut

Python, pandas, Streamlit. Koodin kirjoittamisessa käytin apuna tekoälyä.

## Näin ajat sovelluksen

```
pip install -r requirements.txt
python tee_data.py
streamlit run app.py
```

## Jatkokehitys

- Oikea AI-agentti "Kysy datalta" -osioon, jolloin käyttäjä voi kirjoittaa oman kysymyksen
- Säädata mukaan, koska ulkomaalia myydään enemmän aurinkoisella säällä
- Sama raportti Power BI:llä
