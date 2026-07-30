import pandas as pd
import streamlit as st

st.set_page_config(page_title="Simulador de Pedido")

produtos = {
    "Notebook": 3500.00,
    "Monitor": 1200.00,
    "Teclado": 180.00,
    "Mouse": 90.00,
}

st.title("Simulador de Pedido")
st.write("Preencha as opções para calcular o valor do pedido.")

nome = st.text_input("Nome do cliente")
produto = st.selectbox("Produto", list(produtos.keys()))
quantidade = st.number_input("Quantidade", min_value=1, max_value=20, value=1)
pagamento = st.radio("Forma de pagamento", ["Pix", "Cartão", "Boleto"])
desconto = st.slider("Desconto", min_value=0, max_value=20, value=0, format="%d%%")
entrega = st.checkbox("Adicionar entrega expressa por R$ 40,00")

valor_unitario = produtos[produto]
subtotal = valor_unitario * quantidade
valor_desconto = subtotal * desconto / 100
frete = 40.00 if entrega else 0.00
total = subtotal - valor_desconto + frete

coluna1, coluna2, coluna3 = st.columns(3)
coluna1.metric("Subtotal", f"R$ {subtotal:,.2f}")
coluna2.metric("Desconto", f"R$ {valor_desconto:,.2f}")
coluna3.metric("Total", f"R$ {total:,.2f}")

if st.button("Finalizar pedido"):
    if nome:
        resumo = pd.DataFrame(
            {
                "Informação": [
                    "Cliente",
                    "Produto",
                    "Quantidade",
                    "Pagamento",
                    "Entrega expressa",
                    "Total",
                ],
                "Valor": [
                    nome,
                    produto,
                    quantidade,
                    pagamento,
                    "Sim" if entrega else "Não",
                    f"R$ {total:,.2f}",
                ],
            }
        )
        st.success("Pedido calculado com sucesso.")
        st.table(resumo)
    else:
        st.warning("Digite o nome do cliente.")
