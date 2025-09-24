import streamlit as st
import requests

st.title("🍌 Prédiction de la Qualité d'une Banane")

size = st.slider("Taille", -3.0, 3.0, 0.0)
weight = st.slider("Poids", -3.0, 3.0, 0.0)
sweetness = st.slider("Sucre", -3.0, 3.0, 0.0)
softness = st.slider("Souplesse", -3.0, 3.0, 0.0)
harvest_time = st.slider("Temps de récolte", -3.0, 3.0, 0.0)
ripeness = st.slider("Maturité", -3.0, 3.0, 0.0)
acidity = st.slider("Acidité", -3.0, 3.0, 0.0)

data = {
    "Size": size,
    "Weight": weight,
    "Sweetness": sweetness,
    "Softness": softness,
    "HarvestTime": harvest_time,
    "Ripeness": ripeness,
    "Acidity": acidity
}

if st.button("Prédire la qualité"):
    try:
        response = requests.post("http://localhost:5000/predictQuality", json=data)
        if response.status_code == 200:
            result = response.json()
            st.success(f"Qualité : {result['prediction']} (proba : {result['probability']:.2f})")
        else:
            st.error("Erreur de prédiction")
    except Exception as e:
        st.error(f"Erreur de connexion à l'API Flask : {e}")
