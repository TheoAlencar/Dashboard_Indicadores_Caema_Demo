# tela/lobby.py — a tela inicial: um cartão para cada ano. Clicar abre o painel daquele ano.
from datetime import date

import streamlit as st

from config import ANOS, EMPRESA
from setores import SETOR_INICIAL, SETORES
from tela import navegacao
from tela.componentes import html_limpo, rodape


def cartao_ano_html(ano):
    lista = "".join(f'<span class="ano-setor"><span class="cartao-icone">{s["icone"]}</span>'
                    f'{s["nome"]}</span>' for s in SETORES)
    etiqueta = ('<span class="cartao-responsavel">ano atual</span>'
                if ano == date.today().year else "")
    return html_limpo(f"""
    <div class="cartao cartao-ano">
      <div class="cartao-topo">
        <span class="cartao-titulo">Monitoramento de metas</span>{etiqueta}
      </div>
      <div class="ano-numero">{ano}</div>
      <div class="ano-texto">{len(SETORES)} setores com metas</div>
      <div class="ano-setores">{lista}</div>
    </div>""")


def lobby():
    with st.container(key="lobby"):
        st.markdown('<div class="lobby-titulo">Monitoramento de metas</div>'
                    f'<div class="lobby-sub">{EMPRESA} · escolha o ano</div>',
                    unsafe_allow_html=True)
        for coluna, ano in zip(st.columns(len(ANOS), gap="medium"), ANOS):
            with coluna.container(key=f"cartao_ano_{ano}"):
                st.markdown(cartao_ano_html(ano), unsafe_allow_html=True)
                if st.button(f"Abrir {ano}", key=f"clique_ano_{ano}"):
                    st.switch_page(navegacao.PAGINAS[(ano, SETOR_INICIAL)])
        rodape()
