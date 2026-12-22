# tela/tema.py — a PALETA e a FONTE do painel, num lugar só.
# Quem usa:
#   - tela/estilo.css: cada cor vira uma "variável CSS" (ex.: var(--verde-texto)). O app.py escreve
#     essas variáveis no começo do CSS, a partir deste arquivo (função variaveis_css).
#   - tela/graficos.py: importa as cores daqui.
# Para trocar uma cor no painel inteiro: mude SÓ aqui (e reinicie o Streamlit).
#
# (O .streamlit/config.toml também tem 4 cores do tema do Streamlit — fundo, destaque, texto —
#  porque ele não lê Python. Se mudar "fundo", "destaque" ou "branco" aqui, mude lá também.)

FONTE = "Montserrat, sans-serif"   # usada em todo o painel

CORES = {
    # --- fundo e caixas ---
    "fundo": "#05273E",            # fundo da página (atrás do degradê)
    "borda": "#184674",            # borda dos cartões, caixas e painel do gráfico
    "borda-barra": "#4767A2",      # borda da barra de setores (à esquerda)
    "destaque": "#3EC5FF",         # azul-claro: cartão escolhido, mouse por cima, etiqueta

    # --- textos ---
    "branco": "#FFFFFF",           # títulos e números
    "texto-claro": "#DCEBF7",      # quase branco: valor da meta no gráfico, etiqueta, avisos
    "texto-suave": "#B9D3E6",      # cinza-azulado: nomes secundários, ícones apagados, "sem dado"
    "texto-apagado": "#9FB7CC",    # mais apagado: legendas, datas
    "amarelo": "#FFCD29",          # ícones dos cartões e o setor atual na barra

    # --- resultado (bateu / não bateu a meta) ---
    "verde": "#2BD96B",            # barra do gráfico quando bateu
    "vermelho": "#E5414F",         # barra do gráfico quando não bateu
    "verde-texto": "#4BE38A",      # número/seta verde (mais claro, para ler no fundo azul)
    "vermelho-texto": "#FF6B75",   # número/seta vermelha (o vermelho da barra some no fundo azul)
    "verde-meta": "#9BF7BE",       # o texto "Meta: X" dos cartões
}


# O @import precisa ser a PRIMEIRA regra do CSS: depois de qualquer outra, o navegador ignora.
IMPORTAR_FONTES = (
    "@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400;600;700&display=swap');"
    "@import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@24,400,0,0');"
)


def variaveis_css():
    """Transforma CORES em variáveis CSS: ':root { --fundo: #05273E; ... }'.
    O app.py coloca isso antes do tela/estilo.css, e o CSS usa var(--fundo), var(--borda)..."""
    linhas = "".join(f"--{nome}: {cor}; " for nome, cor in CORES.items())
    return f"{IMPORTAR_FONTES} :root {{ {linhas}--fonte: {FONTE}; }}"
