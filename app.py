import streamlit as st
from src.rag import ask_question
import logging

logging.getLogger("transformers").setLevel(logging.ERROR)
logging.getLogger("streamlit").setLevel(logging.ERROR)

st.title("Ask Prince AI")

question = st.text_input("Ask anything about Prince")

if question:
    answer = ask_question(question)
    st.write(answer)