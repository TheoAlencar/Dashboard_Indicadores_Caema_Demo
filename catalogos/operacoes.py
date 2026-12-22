from catalogos import ind

INDICADORES = [
    ind("perdas", "Perdas na distribuição", "water_drop", regra="menor", regional=True),
    ind("energia", "Consumo de energia (kWh/m³)", "bolt", curto="Energia", regra="menor", formato="decimal4",
        regional=True),
    ind("os_operacionais", "Ordens de serviço no prazo", "schedule", curto="OS no prazo", formato="inteiro",
        unidade="OS", regional=True),
    ind("quimicos", "Produtos químicos (kg/m³)", "science", regra="menor", formato="decimal4",
        regional=True),
    ind("telemetria", "Unidades com telemetria", "settings_remote", formato="inteiro",
        unidade="unidades", pagina=2, area="Automação"),
    ind("macromedidores", "Macromedidores instalados", "speed", formato="inteiro",
        unidade="unidades", pagina=2, area="Medição"),
    ind("qualidade", "Amostras de água dentro do padrão", "verified", pagina=2, area="Qualidade"),
    ind("preventiva", "Manutenção preventiva executada", "build", pagina=2, area="Manutenção"),
]
