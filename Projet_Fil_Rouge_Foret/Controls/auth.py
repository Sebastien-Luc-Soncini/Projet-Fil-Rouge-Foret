
import streamlit as st
from supabase import create_client


# ==========================================
# CONNEXION A SUPABASE
# ==========================================

def get_supabase_client():

    url = st.secrets["supabase"]["url"]
    key = st.secrets["supabase"]["key"]

    supabase = create_client(url, key)

    return supabase

# ==========================================
# RESTAURATION DE LA SESSION
# ==========================================

def get_authenticated_client(access_token, refresh_token):

    supabase = get_supabase_client()

    supabase.auth.set_session(
        access_token,
        refresh_token
    )

    return supabase

# ==========================================
# INSCRIPTION UTILISATEUR
# ==========================================

def sign_up(email, password):

    supabase = get_supabase_client()

    response = supabase.auth.sign_up({
        "email": email,
        "password": password,
        "options": {
            "email_redirect_to": "http://localhost:8501"
        }
    })

    return response

# ==========================================
# CONNEXION UTILISATEUR
# ==========================================

def sign_in(email, password):

    supabase = get_supabase_client()

    response = supabase.auth.sign_in_with_password({
        "email": email,
        "password": password
    })

    return response

# ==========================================
# DECONNEXION UTILISATEUR
# ==========================================

def sign_out(access_token, refresh_token):

    supabase = get_authenticated_client(
        access_token,
        refresh_token
    )

    supabase.auth.sign_out()

# ==========================================
# TEST DE CONNEXION
# ==========================================

def test_supabase_connection():

    try:
        supabase = get_supabase_client()
        return True

    except Exception as e:
        print("Erreur de connexion Supabase :", e)
        return False