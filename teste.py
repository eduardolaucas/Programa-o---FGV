import streamlit as st

st.title('The Venerable Uncle Tompa')
st.write("Esoterica of Abyssinia")

nome = st.text_input("Digite seu nome:")

if nome:
    st.write(nome.upper())
    st.write("Sun City Girls")

st.write("Obrigado por visitar este santuário do som e do mistério.")
