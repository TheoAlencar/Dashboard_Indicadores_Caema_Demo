# tela/painel_geral.py — tela "Painel Geral": resumo da empresa toda em cima e uma caixa por
# regional embaixo, com 3 indicadores e setas ▲▼.
import streamlit as st

from config import REGIONAIS
from tela.componentes import html_limpo
from tela.formatos import MESES, formatar_como
from tela.graficos import bateu_meta



def vazio(valor):
    return valor != valor  # só é verdade para NaN (mês sem dado)


def seta(ind, linha):
    """▲ verde se bateu a meta, ▼ vermelha se não, '--' cinza se o mês não tem dado.
    Usa a 'regra' do catálogo (se mudar lá, a seta muda junto)."""
    if linha.empty or vazio(linha.iloc[0]["Realizado"]) or vazio(linha.iloc[0]["Previsto"]):
        return '<span class="seta neutra">--</span>'
    r = linha.iloc[0]
    if bateu_meta(r["Realizado"], r["Previsto"], ind["regra"]):
        return '<span class="seta verde">▲</span>'
    return '<span class="seta vermelha">▼</span>'


def bloco_indicador(ind, linha, classe):
    """Um indicador: nome, valor + seta e 'Meta: X'."""
    if linha.empty:
        valor, meta = "—", "Sem dados"
    else:
        r = linha.iloc[0]
        valor = formatar_como(r["Realizado"], ind["formato"])
        meta = "Sem meta" if vazio(r["Previsto"]) else \
            f"Meta: {formatar_como(r['Previsto'], ind['formato'])}"
    return f"""
      <div class="{classe}">
        <span class="bloco-nome">{ind['curto'] if classe == 'bloco-metade' else ind['titulo']}</span>
        <span class="bloco-valor">{valor} {seta(ind, linha)}</span>
        <span class="bloco-meta">{meta}</span>
      </div>"""


def painel_geral(df, mes, lugares, indicadores, chaves, regionais=REGIONAIS):
    """Desenha o Painel Geral.
    lugares:     células da grade (a 1ª é a caixa de filtros; as 3 seguintes recebem o resumo)
    indicadores: o catálogo do setor (lista de dicionários com 'chave')
    chaves:      os 3 indicadores de cada caixa: [o de cima (grande), metade esquerda, metade direita]
    df:          tabela do setor com indicador | Regional | Referencia | Realizado | Previsto"""
    por_chave = {i["chave"]: i for i in indicadores if i["chave"] in chaves}
    mes_txt = f"{MESES[mes.month - 1][:3]}/{mes.year}"  # ex.: jan/2026

    def linha(chave, regional):
        return df[(df["indicador"] == chave) & (df["Regional"] == regional)
                  & (df["Referencia"] == mes)]

    # Linha de cima: os 3 indicadores do setor todo (regional "Geral")
    for lugar, chave in zip(lugares[1:], chaves):
        bloco = bloco_indicador(por_chave[chave], linha(chave, "Geral"), "bloco-resumo")
        lugar.markdown(html_limpo(f'<div class="cartao resumo">{bloco}'
                                  f'<span class="cartao-responsavel">Geral · {mes_txt}</span>'
                                  f'</div>'), unsafe_allow_html=True)

    # Grade das regionais: o 1º indicador em cima; os outros dois lado a lado embaixo
    grande, esquerda, direita = chaves
    caixas = []
    for regional in regionais:
        de_cima = bloco_indicador(por_chave[grande], linha(grande, regional), "bloco-perdas")
        meio1 = bloco_indicador(por_chave[esquerda], linha(esquerda, regional), "bloco-metade")
        meio2 = bloco_indicador(por_chave[direita], linha(direita, regional), "bloco-metade")
        caixas.append(f"""
        <div class="regional">
          <div class="regional-topo">
            <span class="regional-nome">{regional}</span><span class="regional-data">{mes_txt}</span>
          </div>
          {de_cima}
          <div class="regional-baixo">{meio1}{meio2}</div>
        </div>""")
    st.markdown(html_limpo(f'<div class="grade-regionais">{"".join(caixas)}</div>'),
                unsafe_allow_html=True)
