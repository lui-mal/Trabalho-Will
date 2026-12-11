# Vou remover todos os prints daqui para o main:
# Assim deixam de ser os exercícios e vira o sistema desejado.
# E vou remover todas as minhas versões iniciais das funções
# Agora o sistema usa apenas as funções que cada um de nós fizemos.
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
   elif imc <= 29.9 : 
      classificacao = "Sobrepeso⚠️"
   else : 
      classificacao = "Obesidade❌"

   alerta = ""

   if verificar_risco == True and imc >= 30:
      alerta = "Risco cardiovascular elevado"

   return classificacao, alerta

def contar_classificacoes(lista_imcs: list) -> tuple[int, int, int, int]:
    # Retorna uma tupla (abaixo, normal, sobrepeso, obesidade) contando quantos pacientes há em cada faixa
    conta_classif = [0, 0, 0, 0]
    dic_classif = {"Abaixo do peso":0,"Peso normal ✅":1,"Sobrepeso ⚠️":2,"Obesidade ❌":3}
    for imc in lista_imcs:
        conta_classif[dic_classif[classificar_imc(imc, False)[0]]] += 1
    return tuple(conta_classif)

def verificar_pressao(sistolica: float, diastolica: float) -> str:
    # Retorna a classificação da pressão conforme a tabela
    classif_pressao = ""
    if (sistolica >= 180 or diastolica >= 120): # ≥ 180 ou ≥ 120 Crise Hipertensiva 
        classif_pressao = "Crise Hipertensiva 🚨"
    elif (sistolica >= 140  or diastolica >= 90): # ≥ 140 ou ≥ 90 Hipertensão 
        classif_pressao = "Hipertensão ⚠️"
    elif (sistolica >= 130 or diastolica >= 80):  # ≥ 130 ou ≥ 80 Pressão Elevada
        classif_pressao = "Pressão Elevada"
    else: # Abaixo desses valores Normal
        classif_pressao = "Normal ✅"
    return classif_pressao

def definir_prioridade(classif_imc: str, classif_pressao: str) -> str:
    # Retorna "URGENTE " se houver crise hipertensiva; 
    if classif_pressao == "Crise Hipertensiva 🚨":
        prioridade = "URGENTE 🚨"
    # "Prioritário " se houver obesidade ou hipertensão;
    elif classif_imc == "Obesidade ❌" or classif_pressao == "Hipertensão ⚠️":
        prioridade =  "Prioritário ⚠️"
    else:# Ou "Normal" se estiver tudo em ordem.
        prioridade = "Normal"
    return prioridade

def emitir_ficha_completa(nome: str, idade: int, peso: float, altura: float, sistolica: float, diastolica: float) -> None:
    # Chama calcular_imc() , classificar_imc() , verificar_pressao() e definir_prioridade()
    imc = calcular_imc(peso, altura)
    classif_imc, alerta = classificar_imc(imc)
    classif_pressao = verificar_pressao(sistolica, diastolica)
    prioridade = definir_prioridade(classif_imc, classif_pressao)
    print("╔" + "═" * 62 + "╗")
    print("║            🏥 CLÍNICA VIDA+ — FICHA COMPLETA                 ║")
    print("╠" + "═" * 62 + "╣")
    print(f"║ {'Paciente':<13}: {nome:<45} ║")
    print(f"║ {'Idade':<13}: {(str(idade) +' anos'):<45} ║")
    print(f"║ {'IMC':<13}: {(str(imc)+' — ' + str(classif_imc)):<45} ║")
    if alerta != "":
        print(f"║ {'Alerta IMC':<13}: {alerta:<45} ║")
    print(f"║ {'Pressão':<13}: {(str(sistolica)+'/'+str(diastolica)+' mmHg — '+str(classif_pressao)):<45} ║")
    print("╠" + "═" * 62 + "╣")
    print(f"║ {'PRIORIDADE':<13}: {prioridade:<45} ║")
    print("╚" + "═" * 62 + "╝")

emitir_ficha_completa("Lui",33,93,1.86,135,90)