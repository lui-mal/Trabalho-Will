def calcular_imc(peso_kg: float, altura_m: float) -> float:
    if peso_kg <= 0 or altura_m <= 0:
        return -1.0

    imc = peso_kg / (altura_m ** 2)
    return round(imc, 1)

imc = calcular_imc(70, 1.75)
print(f"IMC: {imc}")
imc2 = calcular_imc(95, 1.70)
print(f"IMC: {imc2}")
invalido = calcular_imc(-5, 1.70)
print(f"IMC: {invalido}")
