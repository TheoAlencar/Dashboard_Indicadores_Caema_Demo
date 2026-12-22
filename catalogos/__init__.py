# catalogos/ — O QUE cada cartão mostra. Um arquivo por setor. Criar um indicador novo é só
# acrescentar um item na lista (e os dados na planilha): a tela se monta sozinha.
#
# chave:    código do indicador na planilha
# titulo:   texto do cartão            grafico: título do gráfico (sem ele, usa o titulo)
# regra:    "maior" = bom quando Realizado >= Previsto; "menor" = bom quando Realizado <= Previsto
# formato:  "percentual", "inteiro", "decimal2" ou "decimal4"
# unidade:  texto depois de "Meta: X"  icone: ícone do Google Material Symbols
# pagina:   1, 2... (a ORDEM da lista é a ordem dos cartões na tela)
# regional: True = o filtro de Regional vale; False = só existe o total ("Geral")
# area:     etiqueta no canto do cartão (quando não é regional)
# curto:    nome menor, usado nas caixas do Painel Geral
# calculo:  "acumulado" = mostra o acumulado em % da meta do ano


def ind(chave, titulo, icone, regra="maior", formato="percentual", unidade="", pagina=1,
        regional=False, area="", grafico=None, calculo=None, curto=None):
    return {"chave": chave, "titulo": titulo, "icone": icone, "regra": regra, "formato": formato,
            "unidade": unidade, "pagina": pagina, "regional": regional, "area": area,
            "grafico": grafico or titulo, "calculo": calculo,
            "curto": curto or titulo}
