# Calculadora de consumo elétrico inteligente

# Apresentação da calculadora
print("Bem-vindo à Calculadora de Consumo Elétrico Inteligente")
print("Descubra quanto o seu aparelho gasta de energia elétrica por mês") 

# Entrada (recebimento dos dados do aparelho)
aparelho = input("Informe o nome do aparelho: ")
potencia_watts = float(input("Qual é a potência do aparelho (watts): "))
tempo_diario_horas = float(input ("Qual é o tempo médio de uso diário do aparelho (horas): ")) 

# Processamento (cálculo de consumo mensal em kWh e custo estimado R$)
consumo_mensal = (potencia_watts * tempo_diario_horas * 30) / 1000 

tarifa_kwh = 0.75  # Tarifa de energia elétrica em R$/kWh
custo_estimado = consumo_mensal * tarifa_kwh

# Saída (resultado do consumo mensal em kWh) 
print(f"O consumo de energia e o custo estimado mensalmente do aparelho {aparelho} são:")
print(f"Consumo de energia elétrica: {consumo_mensal:.2f} kWh/mês")
print(f"Custo estimado: R$ {custo_estimado:.2f}")