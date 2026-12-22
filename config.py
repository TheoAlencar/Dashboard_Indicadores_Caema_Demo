# config.py — configurações gerais do painel. Para trocar a fonte dos dados, mude só aqui.
from pathlib import Path

PASTA = Path(__file__).parent
EMPRESA = "CAEMA"
AVISO = "Dados fictícios: não representam os resultados reais da companhia"  # aparece no rodapé de todas as páginas

ANOS = [2025, 2026]                       # um cartão por ano na tela inicial


def planilha(ano):
    """Planilha com os resultados do ano (uma aba por setor)."""
    return PASTA / "dados" / f"metas_{ano}.xlsx"


# Regionais fictícias, na ordem em que aparecem na tela. "Geral" é o total da empresa.
REGIONAIS = ["Serra Azul", "Vale Verde", "Porto Claro", "Lagoa Nova", "Campo Belo",
             "Ribeirão Alto", "Monte Sereno", "Boa Fonte", "Pedra Branca", "Rio Manso"]
