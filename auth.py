import streamlit as st
from db import c, conn

def login():
    st.title("Gym Login")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        c.execute("SELECT * FROM admin WHERE username=? AND password=?", (username, password))
        if c.fetchone():
            st.session_state.logged_in = True
        else:
            st.error("Invalid credentials")