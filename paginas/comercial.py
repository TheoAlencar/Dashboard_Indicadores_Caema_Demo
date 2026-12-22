from catalogos.comercial import INDICADORES
from tela.pagina import desenhar

desenhar("COM", INDICADORES, nomes_paginas={1: "Receita", 2: "Clientes", 3: "Painel Geral"},
         painel=["arrecadacao", "eficiencia", "inadimplencia"])
