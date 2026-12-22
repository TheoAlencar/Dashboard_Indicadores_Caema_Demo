# app.py — o "roteador" do painel: decide qual página mostrar.
# Abre na tela inicial (um cartão por ano). Escolhido o ano, cada setor tem a sua página.
# Para abrir:  streamlit run app.py
import streamlit as st

from config import ANOS, PASTA
from setores import SETORES
from tela import navegacao, tema
from tela.lobby import lobby

st.set_page_config(page_title="Monitoramento de metas", page_icon=":material/monitoring:",
                   layout="wide")
# Visual: primeiro as cores/fonte do tela/tema.py (variáveis CSS), depois o estilo.css, que usa elas
css = tema.variaveis_css() + "\n" + (PASTA / "tela/estilo.css").read_text(encoding="utf-8")
st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)

navegacao.LOBBY = st.Page(lobby, title="Monitoramento de metas", url_path="inicio", default=True)

# Uma página para cada setor EM CADA ANO (ex.: /comercial-2026). O arquivo é o mesmo:
# ele descobre o ano aberto com navegacao.ano_atual().
for ano in ANOS:
    for setor in SETORES:
        navegacao.PAGINAS[(ano, setor["sigla"])] = st.Page(
            setor["pagina"], title=f"{setor['nome']} {ano} · Monitoramento de metas",
            url_path=f"{setor['url']}-{ano}")

# position="hidden": esconde o menu padrão do Streamlit, porque usamos a nossa barra de ícones
pagina_atual = st.navigation([navegacao.LOBBY, *navegacao.PAGINAS.values()], position="hidden")
st.session_state["ano"] = next((ano for (ano, _), p in navegacao.PAGINAS.items()
                                if p.url_path == pagina_atual.url_path), None)
pagina_atual.run()
