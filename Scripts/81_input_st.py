import streamlit as st

if 'counter' not in st.session_state:
    st.session_state.counter = 0

def decrementa():
    st.session_state.counter -= 1

def incrementa():
    st.session_state.counter += 1

st.write("Contatore:")

st.button("Decrementa", on_click=decrementa)
st.write(st.session_state.counter)
st.button("Incrementa", on_click=incrementa)
