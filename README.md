# Monitoramento de metas

Painel interativo para acompanhar as metas de cinco setores da CAEMA (Companhia de Saneamento Ambiental do Maranhão):
**Previsto × Realizado**, mês a mês, com filtro por regional.

> **Dados fictícios.** As regionais e todos os números são inventados, não representam os
> resultados reais da companhia e são gerados por [`dados/gerar_dados.py`](dados/gerar_dados.py).

![Painel Comercial](capa.png)

![Painel Geral por regional](painel_geral.png)

## O que o painel faz

- Tela inicial para escolher o ano e navegação por setor
- Cartões com o resultado do mês e a meta; clicar em um cartão abre o gráfico do ano
- Verde ou vermelho conforme a regra do indicador ("maior é melhor" ou "menor é melhor")
- Painel Geral comparando as 10 regionais lado a lado
- Layout adaptado para computador, tablet e celular

## Como rodar

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Como está organizado

| Pasta / arquivo | Função |
|---|---|
| `app.py` | Rotas: uma página por setor e ano |
| `catalogos/` | **O que** mostrar: título, regra, formato e ícone de cada indicador |
| `carregar.py` | Leitura e validação das planilhas |
| `tela/` | **Como** mostrar: cartões, gráfico, navegação, cores e CSS |
| `dados/` | Planilhas fictícias e o script que as gera |

Para criar um indicador, basta incluir uma linha no catálogo e os dados na planilha.

**Tecnologias:** Python, Streamlit, pandas, Plotly, CSS
