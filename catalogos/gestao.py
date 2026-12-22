from catalogos import ind

INDICADORES = [
    ind("pessoal", "Gastos com pessoal (R$)", "group", regra="menor", formato="decimal2",
        area="Pessoas"),
    ind("servicos", "Gastos com serviços (R$)", "home_work", regra="menor", formato="decimal2",
        area="Contratos"),
    ind("materiais", "Gastos com materiais (R$)", "inventory_2", regra="menor",
        formato="decimal2", area="Suprimentos"),
    ind("treinamento", "Programa de treinamento", "menu_book", area="Pessoas",
        unidade="acumulado", calculo="acumulado"),
    ind("seguranca", "Inspeções de segurança do trabalho", "health_and_safety",
        formato="inteiro", unidade="inspeções", area="Segurança"),
    ind("absenteismo", "Absenteísmo", "event_busy", regra="menor", area="Pessoas"),
    ind("contratacoes", "Contratações dentro do prazo", "assignment", area="Suprimentos"),
]
