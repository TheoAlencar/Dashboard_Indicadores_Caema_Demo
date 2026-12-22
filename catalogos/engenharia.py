from catalogos import ind

INDICADORES = [
    ind("gestao_ambiental", "Sistema de gestão ambiental", "eco", area="Ambiental",
        unidade="acumulado", calculo="acumulado"),
    ind("obras_proprias", "Obras com recursos próprios (R$)", "engineering",
        formato="decimal2", area="Obras"),
    ind("obras_conveniadas", "Obras conveniadas (R$)", "handshake", formato="decimal2",
        area="Obras"),
    ind("socioambientais", "Programas socioambientais", "diversity_3", area="Social",
        unidade="acumulado", calculo="acumulado"),
    ind("boletins", "Boletins de medição conformes", "fact_check", formato="inteiro",
        unidade="boletins", area="Contratos"),
    ind("licencas", "Licenças ambientais obtidas", "verified", area="Ambiental",
        unidade="acumulado", calculo="acumulado"),
    ind("prazo_projetos", "Tempo médio de análise de projetos", "timer", regra="menor",
        formato="inteiro", unidade="dias", area="Projetos"),
]
