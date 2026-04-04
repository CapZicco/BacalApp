import streamlit as st

# Titolo semplice senza HTML
st.title("BACALAPP 🐟")
st.write("Locanda Veneta - Calcolo Resa")

# Spazio tra gli elementi
st.divider()

# Input numerico (molto semplice)
peso_secco = st.number_input("Inserisci kg stoccafisso secco:", min_value=0.0, step=0.1)

# Logica di calcolo
if st.button("CALCOLA PRODUZIONE"):
    if peso_secco > 0:
        resa = peso_secco * 2.8
        st.subheader(f"Resa stimata: {resa:.2f} kg")
    else:
        st.error("Inserisci un numero superiore a zero.")

st.divider()
st.caption("Strumento riservato ai Confratelli")
