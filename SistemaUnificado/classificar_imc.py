def classificar_imc(imc: float, verificar_risco: bool = True) -> tuple[str, str]:
    if imc < 0:
        classif = f"Erro, Imc = {imc}"
    elif imc < 18.5:
        classif = "Abaixo do peso"
    elif imc <= 24.9:
        classif = "Peso normal ✅"
    elif imc <= 29.9:
        classif = "Sobrepeso ⚠️"
    else:
        classif = "Obesidade ❌"

    alerta = ""
    if verificar_risco and imc >= 30.0:
        alerta = "Risco cardiovascular elevado 🚨"

    return classif, alerta
