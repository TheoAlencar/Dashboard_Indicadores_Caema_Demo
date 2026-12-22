# tela/componentes.py — peças de tela que todas as páginas usam igual.
# Memória da tela (st.session_state): cada página usa um "prefixo" para não misturar com as outras.
import re

import streamlit as st

from config import AVISO, EMPRESA


def html_limpo(html):
    """Junta o HTML numa linha só. No st.markdown, linha que começa com 4 espaços vira
    'bloco de código' e o HTML apareceria como texto."""
    return re.sub(r"\n\s*", "", html)


def cartao_html(titulo, icone, valor, meta, etiqueta="", ativo=False):
    """Cartão de indicador: título + ícone, valor grande, 'Meta: X' e etiqueta no canto."""
    etiqueta_html = f'<span class="cartao-responsavel">{etiqueta}</span>' if etiqueta else ""
    return html_limpo(f"""
    <div class="cartao{' ativo' if ativo else ''}">
      <div class="cartao-topo">
        <span class="cartao-titulo">{titulo}</span>
        <span class="cartao-icone">{icone}</span>
      </div>
      <div class="cartao-valor">{valor}</div>
      <div class="cartao-rodape">
        <span class="cartao-meta">{meta}</span>{etiqueta_html}
      </div>
    </div>""")


def cartao_clicavel(lugar, html, rotulo, prefixo, chave):
    """Mostra o cartão com um botão invisível por cima: clicar abre o gráfico do indicador."""
    with lugar.container(key=f"cartao_{chave}"):
        st.markdown(html, unsafe_allow_html=True)
        st.button(rotulo, key=f"clique_{chave}", on_click=_selecionar, args=(prefixo, chave))


def _selecionar(prefixo, chave):
    st.session_state[f"{prefixo}selecionado"] = chave


def montar_grade(n_celulas):
    """Cria as células da grade (a 1ª é a caixa de filtros) e devolve (lugares, por_linha).
    Usa o MENOR número de linhas possível (no máximo 5 por linha) e divide igual entre elas.
    Ex.: 5 -> 1 linha; 6 -> 3+3; 7 -> 4+3; 8 -> 4+4."""
    linhas = -(-n_celulas // 5)             # divisão arredondando para cima
    por_linha = -(-n_celulas // linhas)
    grade = st.container(key=f"grade_{por_linha}")
    return grade.columns(n_celulas, gap="small"), por_linha


def altura_do_grafico(n_celulas, por_linha):
    """Com 1 linha de cartões sobra mais espaço: o gráfico fica mais alto."""
    return 440 if n_celulas > por_linha else 580


def ultimo_mes_com_dados(df):
    """O painel abre no mês mais recente que já tem resultado."""
    return df.loc[df["Realizado"].notna(), "Referencia"].max()


def iniciar_estado(prefixo, primeiro_selecionado):
    """Valores iniciais da memória da tela (só na 1ª vez que a página abre)."""
    st.session_state.setdefault(f"{prefixo}pagina", 1)
    st.session_state.setdefault(f"{prefixo}selecionado", primeiro_selecionado)
    return st.session_state[f"{prefixo}pagina"]


def botoes_de_pagina(prefixo, nomes, primeiro_da_pagina):
    """Botões 'Receita | Clientes | Painel Geral'.
    primeiro_da_pagina: {página: indicador que abre no gráfico quando troca para ela}"""
    chave = f"{prefixo}botoes"
    st.session_state.setdefault(chave, st.session_state[f"{prefixo}pagina"])
    st.segmented_control("Página", list(nomes), key=chave, format_func=nomes.get,
                         on_change=_trocar_pagina, label_visibility="collapsed",
                         args=(prefixo, primeiro_da_pagina))


def _trocar_pagina(prefixo, primeiro_da_pagina):
    nova = st.session_state[f"{prefixo}botoes"]
    if nova is None:  # clicou de novo no botão já marcado: continua na mesma página
        st.session_state[f"{prefixo}botoes"] = st.session_state[f"{prefixo}pagina"]
        return
    st.session_state[f"{prefixo}pagina"] = nova
    if nova in primeiro_da_pagina:
        st.session_state[f"{prefixo}selecionado"] = primeiro_da_pagina[nova]


def rodape():
    st.markdown(f'<div class="rodape"><b>{EMPRESA}</b> · {AVISO}</div>', unsafe_allow_html=True)
