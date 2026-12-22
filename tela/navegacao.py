# tela/navegacao.py — a coluna da esquerda de toda página: título do setor, link para trocar de
# ano, barra de ícones para ir aos outros setores e o ícone grande do setor.
import streamlit as st

from setores import SETORES

# O app.py preenche: PAGINAS = (ano, sigla) -> página do Streamlit; LOBBY = a tela inicial
PAGINAS = {}
LOBBY = None


def ano_atual():
    """Ano da página aberta (o app.py guarda na memória antes de abrir a página)."""
    return st.session_state["ano"]


def coluna_esquerda(sigla_atual):
    ano = ano_atual()
    atual = next(s for s in SETORES if s["sigla"] == sigla_atual)
    # O container "lateral" deixa o CSS achar esta coluna para arrumar em telas menores.
    lateral = st.container(key="lateral")
    lateral.markdown(f'<div class="titulo-de">{atual["nome"]}</div>'
                     '<div class="titulo-sub">Monitoramento <br>de metas</div>',
                     unsafe_allow_html=True)
    with lateral.container(key="caixa_ano"):
        st.page_link(LOBBY, label=f"{ano} · trocar ano", icon=":material/calendar_month:")

    barra, lugar_icone = lateral.columns([0.3, 0.7], gap="small")
    with barra.container(key="barra"):
        for setor in SETORES:
            ativo = setor["sigla"] == sigla_atual
            # a "key" vira uma classe CSS: assim o estilo sabe qual ícone pintar de amarelo
            with st.container(key="link_ativo" if ativo else f"link_{setor['url']}"):
                st.page_link(PAGINAS[(ano, setor["sigla"])], label=setor["nome"],
                             icon=f":material/{setor['icone']}:", help=setor["nome"])
    lugar_icone.markdown(f'<div class="ilustracao"><span class="cartao-icone">{atual["icone"]}'
                         '</span></div>', unsafe_allow_html=True)
