from calcular_imc import calcular_imc
from classificar_imc import classificar_imc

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

# emitir_ficha("Lui", 12,100,1.88)