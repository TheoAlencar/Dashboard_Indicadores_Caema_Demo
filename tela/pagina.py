# tela/pagina.py — desenha a página de qualquer setor: coluna da esquerda, filtros, cartões
# clicáveis, gráfico do cartão escolhido e (opcional) o Painel Geral com uma caixa por regional.
# Cada setor só passa o catálogo e os nomes das páginas: ver paginas/.
import streamlit as st

from carregar import carregar
from config import REGIONAIS
from tela import componentes as c
from tela.formatos import formatar_como, nome_mes, nome_mes_curto
from tela.graficos import grafico_colunas
from tela.navegacao import ano_atual, coluna_esquerda
from tela.painel_geral import painel_geral


def acumulado_percentual(tabela):
    """Troca os números do mês pelo ACUMULADO em % da meta do ano:
        Realizado (%) = soma dos Realizados de jan até o mês ÷ soma dos Previstos do ano
        Previsto (%)  = soma dos Previstos de jan até o mês  ÷ soma dos Previstos do ano"""
    tabela = tabela.sort_values("Referencia").copy()
    total = tabela["Previsto"].sum() or float("nan")
    tabela["Realizado"] = tabela["Realizado"].cumsum() / total
    tabela["Previsto"] = tabela["Previsto"].cumsum() / total
    return tabela


def linhas_do(df, ind, regional):
    """As linhas do cartão (o ano todo) na regional escolhida, já com o cálculo do catálogo."""
    onde = regional if ind["regional"] else "Geral"
    tabela = df[(df["indicador"] == ind["chave"]) & (df["Regional"] == onde)]
    return acumulado_percentual(tabela) if ind["calculo"] == "acumulado" else tabela


def valor_e_meta(ind, tabela, mes):
    """O que vai no cartão no mês escolhido: (valor grande, texto da meta)."""
    do_mes = tabela[tabela["Referencia"] == mes]
    if do_mes.empty:
        return "—", "Sem dados neste mês"
    r = do_mes.iloc[0]
    meta = f"Meta: {formatar_como(r['Previsto'], ind['formato'])} {ind['unidade']}".strip()
    return formatar_como(r["Realizado"], ind["formato"]), meta


def desenhar(sigla, indicadores, nomes_paginas=None, painel=None):
    """nomes_paginas: {1: "Receita", 2: "Clientes", ...}; None = uma página só
    painel: 3 chaves [grande, esquerda, direita] para o Painel Geral (a última página)"""
    ano = ano_atual()
    df = carregar(sigla, ano)
    prefixo = f"{sigla}_{ano}_"
    primeiros = {}  # página -> 1º indicador dela
    for i in indicadores:
        primeiros.setdefault(i["pagina"], i["chave"])
    pagina = c.iniciar_estado(prefixo, primeiros[1])
    no_painel = bool(painel) and pagina == max(nomes_paginas)
    da_pagina = [i for i in indicadores if i["pagina"] == pagina]

    esquerda, direita = st.columns([1.9, 8.1], gap="medium")
    with esquerda:
        coluna_esquerda(sigla)

    with direita:
        n_celulas = (len(painel) if no_painel else len(da_pagina)) + 1
        lugares, por_linha = c.montar_grade(n_celulas)

        # 1ª célula: filtros (Mês e, se o setor tiver, Regional) + botões de página
        datas = sorted(df["Referencia"].unique())
        regional = "Geral"
        with lugares[0].container(key="caixa_mes"):
            tem_regional = any(i["regional"] for i in indicadores)
            colunas = st.columns(2 if tem_regional else 1, gap="small")
            mes = colunas[0].selectbox("Mês", datas, format_func=nome_mes_curto if tem_regional else nome_mes,
                                       key=f"{prefixo}mes",
                                       index=datas.index(c.ultimo_mes_com_dados(df)))
            if tem_regional:
                vale = any(i["regional"] for i in da_pagina)
                regional = colunas[1].selectbox("Regional", ["Geral", *REGIONAIS],
                                                key=f"{prefixo}regional", disabled=not vale)
            if nomes_paginas:
                c.botoes_de_pagina(prefixo, nomes_paginas, primeiros)

        if no_painel:
            painel_geral(df, mes, lugares, indicadores, painel)
            c.rodape()
            return

        selecionado = st.session_state[f"{prefixo}selecionado"]
        for lugar, ind in zip(lugares[1:], da_pagina):
            valor, meta = valor_e_meta(ind, linhas_do(df, ind, regional), mes)
            etiqueta = regional if ind["regional"] else ind["area"]
            html = c.cartao_html(ind["titulo"], ind["icone"], valor, meta, etiqueta,
                                 ind["chave"] == selecionado)
            c.cartao_clicavel(lugar, html, ind["titulo"], prefixo, ind["chave"])

        # Gráfico de colunas do cartão escolhido (o ano todo)
        escolhido = next(i for i in indicadores if i["chave"] == selecionado)
        titulo = escolhido["grafico"]
        if escolhido["regional"] and regional != "Geral":
            titulo += f" – {regional}"
        with st.container(key="painel_grafico"):
            fig = grafico_colunas(linhas_do(df, escolhido, regional), titulo, escolhido["regra"],
                                  altura=c.altura_do_grafico(n_celulas, por_linha),
                                  formato=escolhido["formato"])
            st.plotly_chart(fig, width="stretch", config={"displayModeBar": False})
        c.rodape()
