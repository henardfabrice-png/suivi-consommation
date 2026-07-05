import streamlit as st
import pandas as pd
from datetime import date

st.title("📊 Suivi consommation")

if "data" not in st.session_state:
    st.session_state.data = pd.DataFrame(columns=[
        "date", "categorie", "item", "quantite", "unite", "cout"
    ])

st.header("➕ Ajouter")

with st.form("add"):
    d = st.date_input("Date", value=date.today())
    c = st.selectbox("Catégorie", ["Alimentation", "Transport", "Énergie", "Loisirs", "Autre"])
    i = st.text_input("Nom")
    q = st.number_input("Quantité", min_value=0.0)
    u = st.selectbox("Unité", ["kg", "L", "km", "h", "pièce"])
    cost = st.number_input("Coût (€)", min_value=0.0)

    ok = st.form_submit_button("Ajouter")

    if ok:
        st.session_state.data = pd.concat([
            st.session_state.data,
            pd.DataFrame([{
                "date": d,
                "categorie": c,
                "item": i,
                "quantite": q,
                "unite": u,
                "cout": cost
            }])
        ], ignore_index=True)

        st.success("Ajouté ✅")

st.header("📋 Données")
st.dataframe(st.session_state.data)

if not st.session_state.data.empty:
    st.header("📊 Résumé")
    st.write("💰 Total :", st.session_state.data["cout"].sum(), "€")
