from catalogos import ind

INDICADORES = [
    ind("arrecadacao", "Arrecadação (R$)", "payments", formato="decimal2", regional=True),
    ind("faturamento", "Faturamento (R$)", "receipt_long", formato="decimal2", regional=True),
    ind("eficiencia", "Eficiência (arrecadado ÷ faturado)", "percent", regional=True, curto="Eficiência"),
    ind("inadimplencia", "Inadimplência", "money_off", regra="menor", regional=True),
    ind("os_comerciais", "Ordens de serviço no prazo", "schedule", formato="inteiro",
        unidade="OS", pagina=2, regional=True),
    ind("novos_clientes", "Novos clientes", "person_add", formato="inteiro",
        unidade="clientes", pagina=2, regional=True),
    ind("hidrometros", "Hidrômetros instalados", "speed", formato="inteiro",
        unidade="unidades", pagina=2, regional=True),
    ind("satisfacao", "Satisfação no atendimento", "sentiment_satisfied", pagina=2, regional=True),
]
