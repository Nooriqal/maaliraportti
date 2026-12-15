import streamlit as st
import pandas as pd
import altair as alt
import os

st.set_page_config(page_title="Maalien myyntiraportti", layout="wide")

# Jos datatiedostoa ei ole (esim. netissä), tehdään se ensin
if not os.path.exists("myyntidata.csv"):
    import tee_data

df = pd.read_csv("myyntidata.csv")

st.title("Maalien myyntiraportti")
st.caption("Demo – kaikki data on keksittyä")

# Valikot sivupalkissa
st.sidebar.header("Valinnat")
kaikki_alueet = sorted(df["alue"].unique())
alueet = st.sidebar.multiselect("Alue", kaikki_alueet, default=kaikki_alueet)
tuote = st.sidebar.selectbox("Tuote", ["Kaikki"] + sorted(df["tuote"].unique()))
viikot = st.sidebar.slider("Viikot", 1, 52, (1, 52))

# Suodatus valintojen mukaan
valittu = df[df["alue"].isin(alueet)]
if tuote != "Kaikki":
    valittu = valittu[valittu["tuote"] == tuote]
valittu = valittu[(valittu["viikko"] >= viikot[0]) & (valittu["viikko"] <= viikot[1])]

viikkomyynti = valittu.groupby("viikko")["myynti"].sum()
kauppamyynti = (
    valittu.groupby(["kauppa", "alue"])["myynti"]
    .sum()
    .reset_index()
    .sort_values("myynti", ascending=False)
)

valilehti1, valilehti2, valilehti3 = st.tabs(["Raportti", "Tarkistukset", "Kysy datalta"])

# ---------- RAPORTTI ----------
with valilehti1:
    st.metric("Myynti yhteensä (purkkia)", int(valittu["myynti"].sum()))

    st.subheader("Myynti viikoittain")
    kaavio = (
        alt.Chart(viikkomyynti.reset_index())
        .mark_line()
        .encode(
            x=alt.X("viikko:Q", title="Viikko",
                    scale=alt.Scale(domain=[viikot[0], viikot[1]])),
            y=alt.Y("myynti:Q", title="Myynti (purkkia)",
                    scale=alt.Scale(zero=True)),
            tooltip=["viikko", "myynti"],
        )
    )
    st.altair_chart(kaavio, width="stretch")

    st.subheader("Myynti kaupoittain")
    st.dataframe(kauppamyynti, hide_index=True)

# ---------- TARKISTUKSET ----------
with valilehti2:
    st.subheader("Datan tarkistukset")

    def tarkistus(nimi, ok, selitys):
        if ok:
            st.success(f"{nimi}: OK – {selitys}")
        else:
            st.error(f"{nimi}: VIRHE – {selitys}")

    # 1. Onko rivejä oikea määrä?
    kauppoja = df["kauppa"].nunique()
    tuotteita = df["tuote"].nunique()
    odotettu = kauppoja * tuotteita * 52
    tarkistus("Rivimäärä", len(df) == odotettu,
              f"{len(df)} riviä, odotettu {odotettu}")

    # 2. Puuttuuko arvoja?
    puuttuvat = int(df.isna().sum().sum())
    tarkistus("Puuttuvat arvot", puuttuvat == 0,
              f"{puuttuvat} puuttuvaa arvoa")

    # 3. Onko negatiivista myyntiä?
    negatiiviset = int((df["myynti"] < 0).sum())
    tarkistus("Negatiivinen myynti", negatiiviset == 0,
              f"{negatiiviset} riviä, joissa myynti on alle 0")

    # 4. Onko jokaisella kaupalla kaikki 52 viikkoa?
    viikkoja = df.groupby(["kauppa", "tuote"])["viikko"].nunique()
    puuttuu = viikkoja[viikkoja != 52]
    tarkistus("Kaikki viikot mukana", len(puuttuu) == 0,
              f"{len(puuttuu)} kauppaa/tuotetta, joilta puuttuu viikkoja")

    # 5. Täsmäävätkö raportin luvut keskenään?
    summa = int(valittu["myynti"].sum())
    summa_kayra = int(viikkomyynti.sum())
    summa_taulukko = int(kauppamyynti["myynti"].sum())
    tarkistus("Raportin summat täsmäävät",
              summa == summa_kayra == summa_taulukko,
              f"yhteensä {summa}, käyrä {summa_kayra}, taulukko {summa_taulukko}")

# ---------- KYSY DATALTA ----------
with valilehti3:
    st.subheader("Kysy datalta")
    st.write("Vastaukset lasketaan sivupalkin valinnoista.")

    kysymys = st.selectbox("Valitse kysymys", [
        "Mikä kauppa myi eniten?",
        "Mikä alue myi eniten?",
        "Millä viikolla myynti oli suurin?",
        "Paljonko ulkomaalin myynti kasvaa keväällä? (koko data)",
    ])

    if valittu.empty:
        st.warning("Valinnoilla ei löydy dataa.")

    elif kysymys == "Mikä kauppa myi eniten?":
        paras = kauppamyynti.iloc[0]
        st.info(f"{paras['kauppa']} myi eniten: {int(paras['myynti'])} purkkia.")

    elif kysymys == "Mikä alue myi eniten?":
        aluemyynti = valittu.groupby("alue")["myynti"].sum()
        st.info(f"{aluemyynti.idxmax()} myi eniten: {int(aluemyynti.max())} purkkia.")

    elif kysymys == "Millä viikolla myynti oli suurin?":
        st.info(f"Viikolla {viikkomyynti.idxmax()}: {int(viikkomyynti.max())} purkkia.")

    else:
        ulko = df[df["tuote"] == "Ulkomaali"]
        kevat = ulko[ulko["viikko"].between(15, 24)].groupby("viikko")["myynti"].sum().mean()
        muu = ulko[~ulko["viikko"].between(15, 24)].groupby("viikko")["myynti"].sum().mean()
        st.info(
            f"Keväällä (viikot 15–24) ulkomaalia myydään keskimäärin {kevat:.0f} purkkia viikossa, "
            f"muulloin {muu:.0f}. Kevätmyynti on noin {kevat / muu:.1f}-kertainen."
        )
