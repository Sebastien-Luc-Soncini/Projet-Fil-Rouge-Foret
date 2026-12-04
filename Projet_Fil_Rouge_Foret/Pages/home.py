
import streamlit as st
from Controls.data_loader import load_data
import streamlit.components.v1 as components
from pathlib import Path

# Chargement du fichier JavaScript
script_path = Path(__file__).parent.parent / "Assets" / "script.js"

with open(script_path, encoding="utf-8") as f:
    script = f.read()


# ==========================================
# PAGE D'ACCUEIL
# ==========================================

st.title("Projet Fil Rouge - Forêt")

components.html(
    f"""
    <style>
        .foret-anime {{
            display: flex;
            justify-content: center;
            align-items: flex-end;
            gap: 12px;
            height: 70px;
            overflow: hidden;
        }}

        .arbre {{
            display: inline-block;
            font-size: 55px;
            transform-origin: bottom center;
            animation: vent 3s ease-in-out infinite alternate;
        }}

        @keyframes vent {{
            0% {{
                transform: rotate(-5deg);
            }}
            100% {{
                transform: rotate(5deg);
            }}
        }}
    </style>

    <div style="text-align: center; padding: 10px;">
        <div class="foret-anime"></div>
    </div>

    <script>
    {script}
    </script>
    """,
    height=130
)

st.subheader("Analyse de la couverture forestière mondiale")

st.write(
    """
    Bienvenue dans notre application dédiée à l'exploration des données sur la couverture forestière mondiale.

    Ce projet s'appuie sur un dataset regroupant différents indicateurs économiques, 
    sociaux et environnementaux pour plusieurs pays.

    Il comprend une première étape de nettoyage et de préparation des données, 
    suivie d'une analyse statistique et de visualisations interactives 
    afin d'explorer les facteurs liés à la couverture forestière.
    """
)

# ==========================================
# ILLUSTRATIONS
# ==========================================

col1, col2, col3 = st.columns(3)

with col1:
    st.image("Assets/foret.jpg", use_container_width=True)

with col2:
    st.image("Assets/statistiques.png", use_container_width=True)

with col3:
    st.image("Assets/carte.jpg", use_container_width=True)
