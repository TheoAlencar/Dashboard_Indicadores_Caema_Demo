# setores.py — os setores da barra lateral, de cima para baixo.
# icone: nome de um ícone do Google Material Symbols | pagina: arquivo que desenha o setor

SETORES = [
    {"sigla": "COM", "nome": "Comercial",   "icone": "paid",         "url": "comercial",
     "pagina": "paginas/comercial.py"},
    {"sigla": "ENG", "nome": "Engenharia",  "icone": "engineering",  "url": "engenharia",
     "pagina": "paginas/engenharia.py"},
    {"sigla": "OPE", "nome": "Operações",   "icone": "construction", "url": "operacoes",
     "pagina": "paginas/operacoes.py"},
    {"sigla": "ADM", "nome": "Gestão",      "icone": "group",        "url": "gestao",
     "pagina": "paginas/gestao.py"},
    {"sigla": "TEC", "nome": "Tecnologia",  "icone": "computer",     "url": "tecnologia",
     "pagina": "paginas/tecnologia.py"},
]
SETOR_INICIAL = "COM"  # abre quando o ano é escolhido na tela inicial
