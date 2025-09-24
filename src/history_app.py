import streamlit as st
from pymongo import MongoClient
import pandas as pd

st.title("🕓 Historique des Prédictions de Qualité de Bananes")

client = MongoClient("mongodb://localhost:27017/")
db = client["banana_db"]
collection = db["predictions"]

docs = list(collection.find())

if not docs:
    st.info("Aucune prédiction enregistrée pour le moment.")
else:
    rows = []
    for doc in docs:
        row = {**doc["input"], "Prediction": doc["prediction"], "Probability": doc["probability"]}
        rows.append(row)

    df = pd.DataFrame(rows)
    st.dataframe(df)

    st.subheader("📈 Statistiques")
    st.write(df["Prediction"].value_counts())

    choix = st.selectbox("Filtrer par prédiction", options=["Toutes"] + df["Prediction"].unique().tolist())
    if choix != "Toutes":
        st.dataframe(df[df["Prediction"] == choix])
