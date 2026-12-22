# tela/formatos.py — como os números e os meses aparecem na tela (cartões e gráficos usam o mesmo).

MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho",
         "agosto", "setembro", "outubro", "novembro", "dezembro"]


def nome_mes(data):
    """2026-03-01 -> 'março'."""
    return MESES[data.month - 1]


def nome_mes_curto(data):
    """2026-03-01 -> 'mar' (para filtros estreitos)."""
    return nome_mes(data)[:3]


def formatar(valor, com_decimais):
    """Escreve o número no padrão brasileiro."""
    texto = f"{valor:,.2f}" if com_decimais else f"{valor:,.0f}"   # 1,234,567.89
    # troca os separadores do padrão americano pelo brasileiro
    return texto.replace(",", "X").replace(".", ",").replace("X", ".")


def formatar_como(valor, formato):
    """Escreve o número num formato com nome.
    Valor vazio (mês sem dado) vira '—'."""
    if valor is None or valor != valor:  # valor != valor só é verdade para NaN (vazio)
        return "—"
    if formato == "percentual":           # 0,1234 -> 12,34%
        return formatar(valor * 100, True) + "%"
    if formato == "decimal4":             # 0,12345 -> 0,1234
        texto = f"{valor:,.4f}"
        return texto.replace(",", "X").replace(".", ",").replace("X", ".")
    if formato == "inteiro":
        return formatar(valor, False)
    return formatar(valor, True)          # "decimal2" e qualquer outro
