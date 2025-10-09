import streamlit as st

st.set_page_config(page_title="Création PDF Commande", page_icon="🧀",layout="centered")

st.title("Commande Groupe Bel 🧀")

st.write("Renseignez les infos pour le pdf ")

nom_client = st.text_input("Nom du client : ","")

ville_livre = st.text_input("Ville de la livraison : ","")

if st.button("Valider"):
    st.success(f"🟩 Infos reçues : \n\n- **Nom client** : {nom_client}\n- **Ville livrée** : {ville_livre}")