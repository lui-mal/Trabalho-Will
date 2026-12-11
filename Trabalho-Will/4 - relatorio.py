def classificar_imc(imc,verificar_risco=True) -> tuple:
    if imc < 18.5 : 
       classificacao = "Abaixo do peso"
    elif imc <= 24.9 :
       classificacao = "Peso normal"
    elif imc <= 29.9 : 
       classificacao = "Sobrepeso"
    else : 
       classificacao = "Obesidade"

    alerta = ""

    if verificar_risco == True and imc >= 30:
        alerta = "Risco cardiovascular elevado"

    return classificacao, alerta

def calcular_imc_medio(lista_imcs) -> float:
    if len(lista_imcs) == 0:
        return 0.0

    media = sum(lista_imcs) / len(lista_imcs)
    return round(media, 1)

def contar_classificacoes(lista_imcs) -> tuple:

    abaixo = 0
    normal = 0
    sobrepeso = 0
    obesidade = 0

    for imc in lista_imcs: 

        classificacao, alerta = classificar_imc(imc)

        if classificacao == "Abaixo do peso":
            abaixo = abaixo + 1

        elif classificacao == "Peso normal":
            normal = normal + 1

        elif classificacao == "Sobrepeso":
            sobrepeso = sobrepeso + 1

        elif classificacao == "Obesidade":
            obesidade = obesidade + 1

    return abaixo, normal, sobrepeso, obesidade

def relatorio_diario_clinica(nome_unidade, lista_imcs) -> None:
    media = calcular_imc_medio(lista_imcs)

    abaixo,normal,sobrepeso,obesidade = contar_classificacoes(lista_imcs)


    print("╔══════════════════════════════════╗")
    print(f"║     RELATÓRIO - TURNO: {nome_unidade}")
    print("╠══════════════════════════════════╣")

    if len(lista_imcs) == 0:
        print("  Nenhum paciente triado ainda.")

    else:
        print(f"  Pacientes triados : {len(lista_imcs)}")
        print(f"  IMC médio         : {media}")
        print("  --------------------------------")
        print(f"  Abaixo do peso    : {abaixo}")
        print(f"  Peso normal       : {normal}")
        print(f"  Sobrepeso         : {sobrepeso}")
        print(f"  Obesidade         : {obesidade}")

    print("╚══════════════════════════════════╝")

imcs_manha = [22.9, 32.9, 19.5, 27.3, 24.0, 35.1, 21.0]

relatorio_diario_clinica("Manhã", imcs_manha)

print()

relatorio_diario_clinica("Tarde", [])