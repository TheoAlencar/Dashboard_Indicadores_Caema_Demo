# dados/gerar_dados.py — cria as planilhas FICTÍCIAS do painel (metas_2025.xlsx, metas_2026.xlsx).
# Todos os números são inventados: não são resultados reais da companhia. A semente fixa (SEMENTE) faz o
# script gerar sempre os mesmos dados.  Para rodar:  python dados/gerar_dados.py
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent.parent))
from config import ANOS, REGIONAIS, planilha  # noqa: E402

SEMENTE = 42
ULTIMO_MES = {2026: 11}  # meses depois deste ficam sem resultado (ano em andamento)
PORTE = dict(zip(REGIONAIS, [.26, .15, .12, .10, .09, .08, .07, .05, .05, .03]))  # soma 1
SAZONAL = 1 + .08 * np.cos(2 * np.pi * (np.arange(12) - 1) / 12)  # mais consumo no começo do ano

# Indicadores sem regional: chave -> (meta em janeiro, meta em dezembro, desvio médio, variação)
# desvio médio: +0.03 = costuma ficar 3% acima da meta; variação: o quanto oscila de mês a mês
SIMPLES = {
    "OPE": {"telemetria": (40, 95, .02, .05), "macromedidores": (12, 30, -.04, .12),
            "qualidade": (.97, .98, .004, .008), "preventiva": (.85, .92, -.01, .05)},
    "ENG": {"gestao_ambiental": (8, 12, -.03, .12), "obras_proprias": (9e5, 1.6e6, -.04, .10),
            "obras_conveniadas": (2.1e6, 3.4e6, .02, .09), "socioambientais": (15, 24, .04, .12),
            "boletins": (28, 40, .01, .07), "licencas": (3, 5, -.08, .20),
            "prazo_projetos": (25, 20, .03, .12)},
    "ADM": {"pessoal": (4.2e6, 4.5e6, -.01, .025), "servicos": (1.3e6, 1.5e6, .01, .06),
            "materiais": (6.2e5, 7e5, -.03, .09), "treinamento": (20, 30, .03, .10),
            "seguranca": (18, 26, .03, .10), "absenteismo": (.040, .034, .02, .10),
            "contratacoes": (.80, .90, -.01, .06)},
    "TEC": {"disponibilidade": (.990, .995, .001, .004), "chamados": (310, 360, .02, .06),
            "satisfacao_ti": (.85, .90, .02, .03), "melhorias": (6, 11, .03, .15),
            "lgpd": (5, 9, -.02, .12), "tempo_resposta": (45, 30, -.02, .12)},
}
CONTAGENS = {"telemetria", "macromedidores", "gestao_ambiental", "socioambientais", "boletins",
             "licencas", "prazo_projetos", "treinamento", "seguranca", "chamados", "melhorias",
             "lgpd", "tempo_resposta"}


def linhas(indicador, regional, ano, previsto, realizado, casas):
    realizado = np.round(np.asarray(realizado, float), casas)
    realizado[ULTIMO_MES.get(ano, 12):] = np.nan
    return pd.DataFrame({"indicador": indicador, "Regional": regional,
                         "Referencia": pd.date_range(f"{ano}-01-01", periods=12, freq="MS"),
                         "Previsto": np.round(previsto, casas), "Realizado": realizado})


def simples(setor, ano, rng):
    partes = []
    for chave, (jan, dez, desvio, variacao) in SIMPLES[setor].items():
        meta = np.linspace(jan, dez, 12)
        real = meta * (1 + desvio + rng.normal(0, variacao, 12))
        if 0 < dez < 1:                    # percentuais nunca passam de 100%
            real = np.minimum(real, 1)
        partes.append(linhas(chave, "Geral", ano, meta, real, 0 if chave in CONTAGENS else 4))
    return partes


def com_total(partes_regionais, ano, casas):
    """Acrescenta a 'Geral' de um indicador de SOMA (o total é a soma das regionais)."""
    tudo = pd.concat(partes_regionais)
    g = tudo.groupby("Referencia")[["Previsto", "Realizado"]].sum(min_count=1)
    return partes_regionais + [linhas(tudo["indicador"].iloc[0], "Geral", ano,
                                      g["Previsto"].to_numpy(), g["Realizado"].to_numpy(), casas)]


def somaveis(chave, total, desvio, variacao, ano, rng, crescimento, casas=0, sazonal=False):
    partes = []
    for regional, porte in PORTE.items():
        meta = total * porte * crescimento * np.linspace(1, 1.06, 12) * (SAZONAL if sazonal else 1)
        habito = rng.normal(desvio, .03)   # cada regional tem o seu jeito: umas melhores que outras
        partes.append(linhas(chave, regional, ano, meta,
                             meta * (1 + habito + rng.normal(0, variacao, 12)), casas))
    return com_total(partes, ano, casas)


def indices(chave, jan, dez, desvio, variacao, ano, rng):
    """Indicadores que são uma razão (%, kWh/m³): o Geral é a média ponderada pelo porte."""
    meta = np.linspace(jan, dez, 12)
    reais = {r: meta * (1 + rng.normal(desvio, .06) + rng.normal(0, variacao, 12)) for r in PORTE}
    if chave == "satisfacao":
        reais = {r: np.minimum(v, 1) for r, v in reais.items()}
    geral = sum(reais[r] * p for r, p in PORTE.items())
    return [linhas(chave, r, ano, meta, v, 4) for r, v in {**reais, "Geral": geral}.items()]


def comercial(ano, rng, k):
    faturamento = somaveis("faturamento", 9.4e6, .005, .025, ano, rng, k, 2, sazonal=True)
    arrecadacao, eficiencia = [], []
    meta_ef = np.linspace(.86, .90, 12)
    for f in faturamento[:-1]:            # arrecadação = faturamento × eficiência da regional
        ef = meta_ef * (1 + rng.normal(0, .025) + rng.normal(0, .02, 12))
        arrecadacao.append(linhas("arrecadacao", f["Regional"].iloc[0], ano,
                                  f["Previsto"].to_numpy() * meta_ef,
                                  f["Realizado"].to_numpy() * np.minimum(ef, .99), 2))
    arrecadacao = com_total(arrecadacao, ano, 2)
    for a, f in zip(arrecadacao, faturamento):   # eficiência sempre "fecha" com as outras duas
        eficiencia.append(linhas("eficiencia", a["Regional"].iloc[0], ano, meta_ef,
                                 a["Realizado"].to_numpy() / f["Realizado"].to_numpy(), 4))
    return (arrecadacao + faturamento + eficiencia
            + indices("inadimplencia", .145, .12, .01, .04, ano, rng)
            + somaveis("os_comerciais", 5200, .01, .05, ano, rng, k)
            + somaveis("novos_clientes", 900, .02, .09, ano, rng, k)
            + somaveis("hidrometros", 1400, -.02, .09, ano, rng, k)
            + indices("satisfacao", .82, .88, .0, .025, ano, rng))


def operacoes(ano, rng, k):
    melhora = 1 if ano == ANOS[0] else .95  # as metas ficam mais apertadas de um ano para o outro
    return (indices("perdas", .38 * melhora, .34 * melhora, .01, .03, ano, rng)
            + indices("energia", .68 * melhora, .64 * melhora, .0, .025, ano, rng)
            + somaveis("os_operacionais", 7800, .0, .05, ano, rng, k)
            + indices("quimicos", .046 * melhora, .043 * melhora, -.01, .04, ano, rng)
            + simples("OPE", ano, rng))


def gerar():
    for n, ano in enumerate(ANOS):
        rng = np.random.default_rng(SEMENTE + n)
        k = 1.05 ** n                       # 5% de crescimento por ano
        abas = {"COM": comercial(ano, rng, k), "OPE": operacoes(ano, rng, k),
                **{s: simples(s, ano, rng) for s in ("ENG", "ADM", "TEC")}}
        with pd.ExcelWriter(planilha(ano)) as arquivo:
            for aba, partes in abas.items():
                pd.concat(partes).to_excel(arquivo, sheet_name=aba, index=False)
        print("criado:", planilha(ano).name)


if __name__ == "__main__":
    gerar()
