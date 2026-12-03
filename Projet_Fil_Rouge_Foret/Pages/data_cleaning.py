
import streamlit as st
from pathlib import Path
from Controls.data_loader import load_raw_data
from Models.cleaning import clean_data

st.title("Nettoyage des données")
st.subheader("Exploration des données brutes")

df = load_raw_data()

st.write("Aperçu des données brutes avant nettoyage :")

st.dataframe(df.head(10))

if st.button("Lancer le nettoyage"):
    df_clean, valeurs_imputees = clean_data(df)

    colonnes_supprimees = list(set(df.columns) - set(df_clean.columns))

    nb_lignes_supprimees = len(df) - len(df_clean)
    pourcentage_supprime = (nb_lignes_supprimees / len(df)) * 100

    DATA_CLEAN_PATH = Path(__file__).parent.parent / "Data" / "foret_clean.csv"
    df_clean.to_csv(DATA_CLEAN_PATH, index=False)

    st.success("Nettoyage des données terminé !")
    st.info("Fichier foret_clean.csv généré.")

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Lignes avant", len(df))
    col2.metric("Lignes après", len(df_clean))
    col3.metric("Taux de lignes supprimées", f"{pourcentage_supprime:.2f}%")
    col4.metric("Colonnes avant", len(df.columns))
    col5.metric("Colonnes après", len(df_clean.columns))

    st.subheader("Valeurs manquantes remplacées par médiane")

    df_imputations = valeurs_imputees[valeurs_imputees > 0].reset_index()

    df_imputations.columns = ["Colonne", "Valeurs imputées"]

    st.dataframe(df_imputations, use_container_width=True)

    st.metric(
        "Total des valeurs imputées",
        int(valeurs_imputees.sum())
    )

    st.subheader("Aperçu des données nettoyées")
    st.dataframe(df_clean.head(10))