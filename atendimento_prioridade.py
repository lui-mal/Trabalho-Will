# Eu criei essa constante por uma razão puramente estética: 
# Quero fechar a caixa ao dar print com espaçamento correto, 
# e os emojis tem o tamanho de dois caracteres, mesmo contando como um caracter
# Achei mais fácil listar eles do que usar regex, unicodedata, ou ficar contando " " em cada print.
EMOJIS_LARGOS = "✅❌🚨🏥"
LARGURA_COLUNAS = (11 , 38)
def linha(rotulo: str, valor: str) -> str: #Faz a linha ficar bonitinha (considera duas colunas, atributo e valor)
    esq, dir = LARGURA_COLUNAS
    espacos = " " * (dir - largura_visual(valor))
    return f"║ {rotulo:<{esq}}: {valor}{espacos}║"

def largura_visual(texto: str) -> int: #Faz o cálculo compensatório de largura graças aos emojis dentro do texto
    extras = 0
    for c in texto:
        if c in EMOJIS_LARGOS:
            extras += 1
    return len(texto) + extras

def fechar(texto: str) -> str: # Faz a borda ficar bonitinha com o texto dentro, independente dos emojis.
    return "║ " + texto + " " * (61 - largura_visual(texto)) + "║"

# Daqui para baixo é que é o resultado dos exercícios, a parte de cima é puramente questões estéticas.

def calcular_imc(peso_kg: float, altura_m: float) -> float:
    # Se peso_kg ou altura_m <= 0, retornar -1.0 indicando entrada inválida
    # Um obs é que isso também evita o erro de algo dividido por zero.
    imc = 0.0
    if (peso_kg > 0 and altura_m > 0):
        imc = peso_kg / (altura_m ** 2)
    else:
        imc = -1.0
    return round(imc, 1)

def classificar_imc(imc: float, verificar_risco: bool = True) -> tuple[str, str]:
    classif = ""
    risco = ""
    # Considerando que -1.0 é inválido, o 0 não ocorreria pois torna-se -1.0 na outra função.
    if imc <= 0: # Mas também considerando que o seguro morreu de velho, não custa nada checar.
        classif = f"Imc com Erro: {imc}"
    elif imc < 18.5:
        classif = "Abaixo do peso"
    elif imc < 25:
        classif = "Peso normal ✅"
    elif imc < 30: 
        classif = "Sobrepeso ⚠️"
    else: 
        classif = "Obesidade ❌"
        if (verificar_risco): 
            risco = "Risco cardiovascular elevado 🚨" 
    return classif, risco

def emitir_ficha(nome: str, idade: int, peso: float, altura: float) -> None: #Receber: nome , idade , peso e altura
    #Chamar calcular_imc() para obter o IMC
    imc = calcular_imc(peso, altura)
    #Chamar classificar_imc() para obter a classificação e o alerta
    classif, alerta = classificar_imc(imc)
    # Se houver alerta, ele deve aparecer ao lado da classificação; 
    # Se não houver, a linha deve mostrar apenas a classificação=
    # Não precisa retornar nada — apenas imprimir
    print("╔" + "═" * 62 + "╗")
    print(fechar("🏥 CLÍNICA VIDA+ — TRIAGEM"))
    print("╠" + "═" * 62 + "╣")
    print(fechar(f"{'Paciente':<13}: {nome}"))
    print(fechar(f"{'Idade':<13}: {idade} anos"))
    print(fechar(f"{'Peso/Alt':<13}: {peso}kg / {altura}m"))
    print(fechar(f"{'Imc':<13}: {imc}"))
    print(fechar(f"{'Classificação':<13}: {classif}{(' '+alerta) if alerta != '' else ''}"))
    print("╚" + "═" * 62 + "╝")

def calcular_imc_medio(lista_imcs: list) -> float:
    # Recebe uma lista de valores de IMC e retorna a média geral, arredondada para 1 casa
    # Retorna 0.0 se a lista for vazia
    media_geral = 0.0
    if len(lista_imcs) != 0:
        media_geral = round(sum(lista_imcs) / len(lista_imcs), 1)
    return media_geral

def contar_classificacoes(lista_imcs: list) -> tuple[int, int, int, int]:
    # Retorna uma tupla (abaixo, normal, sobrepeso, obesidade) contando quantos pacientes há em cada faixa
    conta_classif = [0, 0, 0, 0]
    dic_classif = {"Abaixo do peso":0,"Peso normal ✅":1,"Sobrepeso ⚠️":2,"Obesidade ❌":3}
    for imc in lista_imcs:
        conta_classif[dic_classif[classificar_imc(imc, False)[0]]] += 1
    return tuple(conta_classif)

def relatorio_diario_clinica(turno: str, lista_imcs: list) -> None:
    print("╔" + "═" * 62 + "╗")
    print(fechar(f"RELATÓRIO — TURNO: {turno.upper().strip()}"))
    print("╠" + "═" * 62 + "╣")
    if len(lista_imcs) > 0:
        pacientes_triados = len(lista_imcs)
        imc_medio = calcular_imc_medio(lista_imcs)
        conta_classif = contar_classificacoes(lista_imcs)
        print(fechar(f"{'Pacientes triados':<17} : {pacientes_triados}"))
        print(fechar(f"{'IMC médio':<17} : {imc_medio}"))
        print("╠" + "═" * 62 + "╣")
        print(fechar(f"{'Abaixo do peso':<17} : {conta_classif[0]}"))
        print(fechar(f"{'Peso normal':<17} : {conta_classif[1]}"))
        print(fechar(f"{'Sobrepeso':<17} : {conta_classif[2]}"))
        print(fechar(f"{'Obesidade':<17} : {conta_classif[3]}"))
    else:
        print(fechar("Nenhum paciente triado ainda."))
    print("╚" + "═" * 62 + "╝")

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
    print(fechar("🏥 CLÍNICA VIDA+ — FICHA COMPLETA"))
    print("╠" + "═" * 62 + "╣")
    print(fechar(f"{'Paciente':<13}: {nome}"))
    print(fechar(f"{'Idade':<13}: {idade} anos"))
    print(fechar(f"{'IMC':<13}: {imc} — {classif_imc}"))
    if alerta != "":
        print(fechar(f"{'Alerta IMC':<13}: {alerta}"))
    print(fechar(f"{'Pressão':<13}: {sistolica}/{diastolica} mmHg — {classif_pressao}"))
    print("╠" + "═" * 62 + "╣")
    print(fechar(f"{'PRIORIDADE':<13}: {prioridade}"))
    print("╚" + "═" * 62 + "╝")
