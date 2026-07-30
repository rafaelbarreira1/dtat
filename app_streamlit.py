import streamlit as st
import os
from groq import Groq

# Configurar chave da API
os.environ["GROQ_API_KEY"] = ""

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def chat_groq(prompt):
    completion = client.chat.completions.create(
        model="meta-llama/llama-4-scout-17b-16e-instruct",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=1024
    )
    return completion.choices[0].message.content

st.title("Chat com Groq")

user_input = st.text_input("Digite sua pergunta:")

if st.button("Enviar") and user_input:
    with st.spinner("Processando..."):
        response = chat_groq(user_input)
        st.write("**Resposta:**")
        st.write(response)