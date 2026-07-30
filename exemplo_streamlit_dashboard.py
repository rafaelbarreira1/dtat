import pandas as pd
import streamlit as st

st.set_page_config(page_title="Painel de Vendas", layout="wide")

dados = pd.DataFrame(
    {
        "Mês": [
            "Janeiro",
            "Janeiro",
            "Janeiro",
            "Fevereiro",
            "Fevereiro",
            "Fevereiro",
            "Março",
            "Março",
            "Março",
        ],
        "Vendedor": [
            "Ana",
            "Bruno",
            "Carla",
            "Ana",
            "Bruno",
            "Carla",
            "Ana",
            "Bruno",
            "Carla",
        ],
        "Vendas": [12000, 9500, 11000, 13500, 10200, 12800, 15000, 11700, 14100],
        "Meta": [11000, 10000, 10500, 12000, 10500, 11500, 13000, 11000, 12500],
    }
)

st.title("Painel de Vendas")
st.write("Use os filtros para analisar os resultados dos vendedores.")

vendedor = st.sidebar.selectbox(
    "Vendedor",
    ["Todos"] + sorted(dados["Vendedor"].unique().tolist()),
)

meses = st.sidebar.multiselect(
    "Meses",
    dados["Mês"].unique().tolist(),
    default=dados["Mês"].unique().tolist(),
)

filtro = dados[dados["Mês"].isin(meses)]

if vendedor != "Todos":
    filtro = filtro[filtro["Vendedor"] == vendedor]

vendas_totais = filtro["Vendas"].sum()
meta_total = filtro["Meta"].sum()
percentual_meta = vendas_totais / meta_total * 100 if meta_total > 0 else 0

coluna1, coluna2, coluna3 = st.columns(3)
coluna1.metric("Vendas totais", f"R$ {vendas_totais:,.2f}")
coluna2.metric("Meta total", f"R$ {meta_total:,.2f}")
coluna3.metric("Atingimento da meta", f"{percentual_meta:.1f}%")

st.subheader("Dados filtrados")
st.dataframe(filtro, use_container_width=True)

st.subheader("Vendas por vendedor")
vendas_vendedor = filtro.groupby("Vendedor")["Vendas"].sum()
st.bar_chart(vendas_vendedor)

st.subheader("Vendas por mês")
vendas_mes = filtro.groupby("Mês")["Vendas"].sum().reindex(["Janeiro", "Fevereiro", "Março"])
st.line_chart(vendas_mes)
