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

classif, alerta = classificar_imc(22.9)
print(f"{classif} {alerta}")

classif2, alerta2 = classificar_imc(32.9)
print(f"{classif2} {alerta2}")

classif3, alerta3 = classificar_imc(27.3, verificar_risco=False)
print(f"{classif3} {alerta3}")