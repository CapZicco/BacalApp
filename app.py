import streamlit as st

# Configurazione base
st.set_page_config(page_title="BacalApp", page_icon="🐟")

# Estetica semplificata per evitare errori di versione
st.markdown("<h1 style='text-align: center; color: #800020;'>BACALAPP 🐟</h1>", unsafe_content_html=True)
st.markdown("<p style='text-align: center;'>Locanda Veneta - Calcolo Resa</p>", unsafe_content_html=True)

st.write("---")

# Input dei dati
peso_secco = st.number_input("Inserisci kg stoccafisso secco:", min_value=0.0, step=0.1, format="%.2f")

# Pulsante di calcolo
if st.button("CALCOLA PRODUZIONE"):
    if peso_secco > 0:
        resa = peso_secco * 2.8
        st.success(f"### Resa stimata: {resa:.2f} kg")
        st.info(f"Consiglio: Per {resa:.1f} kg di prodotto, prepara i contenitori.")
    else:
        st.warning("Inserisci un peso valido!")

st.write("---")
st.caption("Strumento per i Confratelli della Locanda Veneta")
