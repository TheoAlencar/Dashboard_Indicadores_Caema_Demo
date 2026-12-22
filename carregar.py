# carregar.py — lê a planilha de um ano e devolve a tabela de um setor:
#   indicador | Regional | Referencia | Previsto | Realizado
# Mês sem resultado vem vazio (NaN) e o painel mostra "—".
import pandas as pd
import streamlit as st

from config import planilha

COLUNAS = ["indicador", "Regional", "Referencia", "Previsto", "Realizado"]


def ler_setor(sigla, ano):
    """Lê e valida a aba do setor (uma aba por setor, com o nome da sigla)."""
    df = pd.read_excel(planilha(ano), sheet_name=sigla)
    faltando = set(COLUNAS) - set(df.columns)
    if faltando:
        raise ValueError(f"A aba {sigla} de {ano} está sem as colunas: {sorted(faltando)}")
    df["Referencia"] = pd.to_datetime(df["Referencia"])
    for coluna in ("Previsto", "Realizado"):
        df[coluna] = pd.to_numeric(df[coluna], errors="coerce")
    return df[COLUNAS]


@st.cache_data(ttl=600, show_spinner="Carregando dados...")
def carregar(sigla, ano):
    """Igual a ler_setor, mas guarda o resultado por 10 min (não relê a planilha a cada clique)."""
    return ler_setor(sigla, ano)
