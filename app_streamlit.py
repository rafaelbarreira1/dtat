import streamlit as st
import os
from groq import Groq

# Configurar chave da API
os.environ["GROQ_API_KEY"] = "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"

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

def chat_groq(prompt):
    completion = client.chat.completions.create(
        model="openai/gpt-oss-120b",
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
