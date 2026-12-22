from catalogos.operacoes import INDICADORES
from tela.pagina import desenhar

desenhar("OPE", INDICADORES, nomes_paginas={1: "Operação", 2: "Projetos", 3: "Painel Geral"},
         painel=["perdas", "energia", "os_operacionais"])
