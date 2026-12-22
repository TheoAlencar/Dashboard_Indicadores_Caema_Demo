from catalogos import ind

INDICADORES = [
    ind("disponibilidade", "Disponibilidade dos servidores", "dns", area="Infra"),
    ind("chamados", "Chamados resolvidos no prazo", "support_agent", formato="inteiro",
        unidade="chamados", area="Suporte"),
    ind("satisfacao_ti", "Satisfação com o atendimento de TI", "thumb_up", area="Suporte"),
    ind("melhorias", "Melhorias entregues em sistemas", "code", formato="inteiro",
        unidade="entregas", area="Sistemas"),
    ind("lgpd", "Plano de adequação à LGPD", "shield", area="Segurança",
        unidade="acumulado", calculo="acumulado"),
    ind("tempo_resposta", "Tempo médio de resposta", "timer", regra="menor", formato="inteiro",
        unidade="minutos", area="Suporte"),
]
