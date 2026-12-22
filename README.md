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

## O fluxo completo

No sistema real, o painel é a última etapa de um processo automatizado:

```mermaid
flowchart LR
    A[Dados dos setores] --> B[n8n<br/>calcula os indicadores]
    B --> C[Google Sheets<br/>guarda os resultados]
    C --> D[pandas<br/>lê, valida e padroniza]
    D --> E[Streamlit + Plotly<br/>mostra o painel]
```

1. **Automação:** o n8n lê as planilhas dos setores, calcula os indicadores e grava os resultados
   no Google Sheets.
2. **Leitura:** o painel lê as planilhas com pandas e padroniza os dados dos setores.
3. **Visualização:** os cartões e gráficos comparam o Realizado com o Previsto. O painel guarda os
   dados por 10 minutos e depois lê de novo, então acompanha as atualizações da planilha.

### A automação no n8n

![Fluxo de automação no n8n](fluxo_n8n.png)

*Exemplo de como funciona: este é o fluxo que atualiza **um** dos setores. Os blocos de "Área A" a
"Área H" são as áreas desse setor. Os nomes e as anotações foram alterados para não expor
informações internas.*

1. **Início:** roda sozinho todo dia útil, às 8h.
2. **Leitura:** cria uma cópia temporária da planilha de origem, lê os dados e apaga a cópia.
3. **Mapeamento:** separa as abas e aplica a cada área o seu próprio mapa de células.
4. **Trava de segurança:** compara os meses anteriores com o que já está salvo. Se o histórico
   mudou, a gravação é barrada.
5. **Resultado:** grava os valores novos, barra a aba ou encerra quando não há nada novo.

**Nesta demonstração**, a automação não está incluída: as etapas do n8n e do Google Sheets são
substituídas pelas planilhas fictícias da pasta `dados/`. A leitura e a visualização seguem a mesma ideia.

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
