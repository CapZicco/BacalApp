import streamlit as st

st.set_page_config(page_title="BacalApp", page_icon="🐟")

# Stile Bordeaux Locanda
st.markdown("""
    <style>
    .stButton>button { background-color: #800020; color: white; border-radius: 10px; height: 3em; }
    h1 { color: #800020; }
    </style>
    """, unsafe_content_html=True)

st.title("BACALAPP 🐟")
st.write("Calcolo resa per la Locanda Veneta")

peso_secco = st.number_input("Kg stoccafisso secco:", min_value=0.0, step=0.1)

if st.button("CALCOLA RESA"):
    if peso_secco > 0:
        resa = peso_secco * 2.8
        st.success(f"### Resa stimata: {resa:.2f} kg")
    else:
        st.warning("Inserisci i kg!")
