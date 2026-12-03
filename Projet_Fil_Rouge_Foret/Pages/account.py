
import streamlit as st
from Controls.auth import sign_up, sign_in, sign_out
from pathlib import Path


# ==========================================
# PAGE ESPACE UTILISATEUR
# ==========================================

st.title("Espace utilisateur")

st.markdown("""
Créez un compte ou connectez-vous pour accéder au téléchargement
de notre jeu de données nettoyé.
""")

st.divider()

# ==========================================
# INSCRIPTION ET CONNEXION
# ==========================================

tab_inscription, tab_connexion = st.tabs([
    "Créer un compte",
    "Se connecter"
])

# FORMULAIRE D'INSCRIPTION

with tab_inscription:

    st.subheader("Créer un compte")

    with st.form("form_inscription"):

        email = st.text_input("Adresse e-mail")
        password = st.text_input(
            "Mot de passe",
            type="password"
        )

        inscription = st.form_submit_button("S'inscrire")

        if inscription:

            if email and password:

                try:
                    response = sign_up(email, password)

                    st.success(
                        "Inscription effectuée ! "
                        "Vérifiez votre boîte mail pour confirmer votre adresse."
                    )

                except Exception as e:
                    st.error(f"Erreur lors de l'inscription : {e}")

            else:
                st.warning("Veuillez remplir tous les champs.")


# FORMULAIRE DE CONNEXION

with tab_connexion:

    st.subheader("Se connecter")

    with st.form("form_connexion"):

        email_login = st.text_input("Adresse e-mail")
        password_login = st.text_input(
            "Mot de passe",
            type="password"
        )

        connexion = st.form_submit_button("Connexion")

        if connexion:

            if email_login and password_login:

                try:
                    response = sign_in(email_login, password_login)

                    if response.session:

                        st.session_state.access_token = response.session.access_token
                        st.session_state.refresh_token = response.session.refresh_token
                        st.session_state.user_email = response.user.email

                        st.success("Connexion réussie !")

                    else:
                        st.warning("Connexion effectuée, mais aucune session active n'a été créée.")

                except Exception as e:
                    st.error(f"Erreur de connexion : {e}")

                else:
                    st.warning("Veuillez remplir tous les champs.")

# ==========================================
# GESTION DE LA SESSION UTILISATEUR
# ==========================================

if "access_token" not in st.session_state:
    st.session_state.access_token = None

if "refresh_token" not in st.session_state:
    st.session_state.refresh_token = None

if "user_email" not in st.session_state:
    st.session_state.user_email = None

# ==========================================
# TELECHARGEMENT DES DONNEES NETTOYEES
# ==========================================

if st.session_state.access_token:

    st.divider()

    st.subheader("Télécharger les données nettoyées")

    chemin_fichier = (
        Path(__file__).parent.parent
        / "Data"
        / "foret_clean.csv"
    )

    if chemin_fichier.exists():

        with open(chemin_fichier, "rb") as fichier:
            contenu = fichier.read()

        st.download_button(
            label="Télécharger le fichier CSV",
            data=contenu,
            file_name="foret_clean.csv",
            mime="text/csv"
        )

    else:
        st.warning(
            "Le fichier nettoyé n'existe pas encore. "
            "Veuillez lancer le nettoyage des données."
        )

# ==========================================
# DECONNEXION
# ==========================================

if st.session_state.access_token:

    st.divider()

    st.write(
        f"Utilisateur connecté : {st.session_state.user_email}"
    )

    if st.button("Se déconnecter"):

        try:
            sign_out(
                st.session_state.access_token,
                st.session_state.refresh_token
            )

            st.session_state.access_token = None
            st.session_state.refresh_token = None
            st.session_state.user_email = None

            st.success("Déconnexion réussie !")
            st.rerun()

        except Exception as e:
            st.error(f"Erreur lors de la déconnexion : {e}")