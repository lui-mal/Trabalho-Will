def calcular_imc(peso_kg: float, altura_m: float) -> float:
    if peso_kg <= 0 or altura_m <= 0:
        return -1.0

    imc = peso_kg / (altura_m ** 2)
    return round(imc, 1)

def classificar_imc(imc,verificar_risco=True) -> tuple:
   
   if imc < 0:
      classificacao = f"Erro, Imc {imc}"
   elif imc < 18.5 : 
      classificacao = "Abaixo do peso"
   elif imc <= 24.9 :
      classificacao = "Peso normal✅" 
      # Esses emojis dificultam a diagramação
   elif imc <= 29.9 : 
      classificacao = "Sobrepeso⚠️" 
      # Mas eu solucionei esse detalhe:
   else : 
      classificacao = "Obesidade❌" 
      # A solução está no arquivo "main" dentro da pasta "main".

   alerta = ""

   if verificar_risco == True and imc >= 30:
      alerta = "Risco cardiovascular elevado"

   return classificacao, alerta

def emitir_ficha(nome: str, idade: int, peso: float, altura: float) -> None: #Receber: nome , idade , peso e altura
    #Chamar calcular_imc() para obter o IMC
    imc = calcular_imc(peso, altura)
    #Chamar classificar_imc() para obter a classificação e o alerta
    classif, alerta = classificar_imc(imc)
    # Se houver alerta, ele deve aparecer ao lado da classificação; 
    # Se não houver, a linha deve mostrar apenas a classificação=
    # Não precisa retornar nada — apenas imprimir
    print("╔" + "═" * 62 + "╗")
    print("║            🏥 CLÍNICA VIDA+ — FICHA COMPLETA                 ║")
    print("╠" + "═" * 62 + "╣")
    print(f"║ {'Paciente':<13}: {nome:<45} ║")
    print(f"║ {'Idade':<13}: {(str(idade)+' anos'):<45} ║")
    print(f"║ {'Peso/Alt':<13}: {(str(peso)+'kg / '+str(altura)+'m'):<45} ║")
    print(f"║ {'Imc':<13}: {imc:<45} ║")
    print(f"║ {'Classificação':<13}: {(classif+((' '+alerta) if alerta != '' else '')):<45} ║")
    print("╚" + "═" * 62 + "╝")

emitir_ficha("Lui", 12,100,1.88)