# tela/graficos.py — gráfico de colunas por mês.
#   - Previsto (meta): barra "vazada", só com contorno claro, com o valor em pé ao lado
#   - Realizado: barra cheia no mesmo lugar, verde se bateu a meta, vermelha se não
import plotly.graph_objects as go

from tela.formatos import formatar_como, nome_mes
from tela.tema import CORES, FONTE

# Cores: todas vêm da paleta do tela/tema.py (para mudar, mude lá)
VERDE = CORES["verde"]
VERMELHO = CORES["vermelho"]
# Cores só para o TEXTO: o vermelho da barra é escuro demais para ler sobre o fundo azul
TEXTO_VERDE = CORES["verde-texto"]
TEXTO_VERMELHO = CORES["vermelho-texto"]
BRANCO = CORES["branco"]
COR_META = CORES["texto-claro"]    # valor da meta ao lado da barra: quase branco
CONTORNO_META = "rgba(255, 255, 255, 0.75)"  # contorno da barra vazada (branco 75%)
BARGAP = 0.4  # espaço entre as barras (40% de cada mês); a barra ocupa os outros 60%


def bateu_meta(realizado, previsto, regra):
    """regra 'maior': bom quando realizado >= previsto; 'menor': bom quando realizado <= previsto."""
    if regra == "menor":
        return realizado <= previsto
    return realizado >= previsto


def grafico_colunas(tabela, titulo, regra, altura=440, formato="decimal2"):
    """Recebe as linhas de UM indicador (todos os meses) e devolve a figura do Plotly.
    altura:  em pixels (a página com menos cartões usa um gráfico mais alto).
    formato: "percentual", "inteiro", "decimal2" ou "decimal4" (ver formatos.formatar_como).
    Mês sem dado (vazio) fica sem barra e sem número."""
    tabela = tabela.sort_values("Referencia")
    meses = [nome_mes(d) for d in tabela["Referencia"]]
    realizado = tabela["Realizado"].tolist()
    previsto = tabela["Previsto"].tolist()
    decimais = formato != "inteiro"

    def formatar(v):
        return formatar_como(v, formato)

    bateu = [bateu_meta(r, p, regra) for r, p in zip(realizado, previsto)]

    fig = go.Figure()

    # 1) Realizado: barra cheia colorida, com cantinhos arredondados (fica por baixo)
    fig.add_bar(x=meses, y=realizado, name="Realizado",
                marker=dict(color=[VERDE if b else VERMELHO for b in bateu], cornerradius=4),
                customdata=[formatar(v) for v in realizado],
                hovertemplate="%{x}<br>Realizado: %{customdata}<extra></extra>")

    # 2) Previsto: barra vazada com contorno claro, por cima da outra
    fig.add_bar(x=meses, y=previsto, name="Previsto",
                marker=dict(color="rgba(0,0,0,0)", cornerradius=4,
                            line=dict(color=CONTORNO_META, width=1.2)),
                customdata=[formatar(v) for v in previsto],
                hovertemplate="%{x}<br>Meta: %{customdata}<extra></extra>")

    # 3) Número do Realizado logo acima da barra mais alta do mês (a cheia ou a da meta),
    #    assim nunca fica em cima de outra coisa. Sem caixa: só o número colorido em negrito.
    tamanho = 12 if decimais else 14
    for mes, valor, prev, ok in zip(meses, realizado, previsto, bateu):
        if valor != valor:  # mês sem dado (vazio): sem número em cima
            continue
        altura_barras = max(v for v in (valor, prev, 0) if v == v)  # ignora o que for vazio
        fig.add_annotation(x=mes, y=altura_barras, yanchor="bottom", yshift=4,
                           text=f"<b>{formatar(valor)}</b>", showarrow=False,
                           font=dict(color=TEXTO_VERDE if ok else TEXTO_VERMELHO,
                                     size=tamanho, family=FONTE))

    # 4) Valor da meta em cinza, EM PÉ, colado no lado esquerdo da barra vazada. Em pé porque o espaço entre as barras é estreito
    #    e números grandes (ex.: 12.345.678,90) não cabem deitados.
    #    Posição: no eixo de meses, cada mês é o número 0, 1, 2...; a barra ocupa 60% do espaço
    #    (bargap=0.4), então o lado esquerdo dela fica em "número do mês - 0,3".
    for i, prev in enumerate(previsto):
        if prev != prev:  # mês sem meta (vazio): nada ao lado
            continue
        fig.add_annotation(x=i - (1 - BARGAP) / 2, y=0, xanchor="right", yanchor="bottom",
                           xshift=-1, textangle=-90, text=f"<b>{formatar(prev)}</b>",
                           showarrow=False, font=dict(color=COR_META, size=12, family=FONTE))

    fig.update_layout(
        barmode="overlay",  # as duas barras no mesmo lugar, uma por cima da outra
        bargap=BARGAP,
        showlegend=False,
        title=dict(text=titulo, x=0.5, xanchor="center",
                   font=dict(color=BRANCO, size=15, family=FONTE)),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        margin=dict(l=10, r=10, t=45, b=10),
        height=altura,
        font=dict(family=FONTE, color=BRANCO),
        xaxis=dict(showgrid=False, tickfont=dict(color=BRANCO, size=11)),
        yaxis=dict(visible=False, showgrid=False),
    )
    return fig
