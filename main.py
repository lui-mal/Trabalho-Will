# Quero fechar a caixa ao dar print com espaçamento correto, 
# e os emojis tem o tamanho de dois caracteres, mesmo contando como um caracter
# Achei mais fácil listar eles do que usar regex, unicodedata, ou ficar contando " " em cada print.
from calcular_imc import calcular_imc
from classificar_imc import classificar_imc
from atendimento_prioridade import verificar_pressao
from atendimento_prioridade import definir_prioridade
from relatorio import calcular_imc_medio
from relatorio import contar_classificacoes
EMOJIS_LARGOS = "✅❌🚨🏥⚠️" #Está dando errado quando o print tem ⚠️, a borda sai.
LARGURA_COLUNAS = (11 , 45)

def linha(rotulo: str, valor: str) -> str: 
    #Faz a linha ficar bonitinha (duas colunas, atributo e valor)
    esq, dir = LARGURA_COLUNAS
    espacos = " " * (dir - largura_visual(valor))
    return f"║ {rotulo:<{esq}}: {valor}{espacos}║"

def largura_visual(texto: str) -> int: 
    #Faz o cálculo compensatório de largura graças aos emojis dentro do texto
    extras = 0
    for c in texto:
        if c in EMOJIS_LARGOS:
            extras += 1
        if c == "⚠":
            # Se as linhas com o emoji ⚠️ estiverem erradas, corrija aqui 
            extras -= 3  # meu console desenha o ⚠️ sem ocupar espaço
    return len(texto) + extras

def fechar(texto: str) -> str: # Faz a borda ficar bonitinha com o texto dentro, independente dos emojis.
    return "║ " + texto + " " * (61 - largura_visual(texto)) + "║"

# Vou mover as funções com print para cá, acabar com os loops de importação
# Então também vou remover todas as formatações do que tinha feito antes.
# Para ver com formatação é aqui, no main :)

def emitir_ficha(nome: str, idade: int, peso: float, altura: float) -> None:
    # Chama calcular_imc() e classificar_imc(); só imprime, não retorna nada
    imc = calcular_imc(peso, altura)
    classif, alerta = classificar_imc(imc)
    if alerta != "":
        classif = classif + " " + alerta
    print("╔" + "═" * 62 + "╗")
    print(fechar("🏥 CLÍNICA VIDA+ — TRIAGEM"))
    print("╠" + "═" * 62 + "╣")
    print(fechar(f"{'Paciente':<13}: {nome}"))
    print(fechar(f"{'Idade':<13}: {idade} anos"))
    print(fechar(f"{'Peso/Alt':<13}: {peso} kg / {altura} m"))
    print("╠" + "═" * 62 + "╣")
    print(fechar(f"{'IMC':<13}: {imc}"))
    print(fechar(f"{'Classificação':<13}: {classif}"))
    print("╚" + "═" * 62 + "╝")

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

def relatorio_diario_clinica(nome_unidade, lista_imcs):
    
    media = calcular_imc_medio(lista_imcs)
    abaixo,normal,sobrepeso,obesidade = contar_classificacoes(lista_imcs)

    print("╔" + "═" * 62 + "╗")
    print(fechar(f"RELATÓRIO - TURNO — {nome_unidade}"))
    print("╠" + "═" * 62 + "╣")
    if len(lista_imcs) == 0:
        print(fechar("  Nenhum paciente triado ainda."))

    else:
        print(fechar(f"Pacientes triados : {len(lista_imcs)}"))
        print(fechar(f"{'IMC médio':<17} : {media}"))
        print("╠" + "═" * 62 + "╣")
        print(fechar(f"{'Abaixo do peso':<17} : {abaixo}"))
        print(fechar(f"{'Peso normal':<17} : {normal}"))
        print(fechar(f"{'Sobrepeso':<17} : {sobrepeso}"))
        print(fechar(f"{'Obesidade':<17} : {obesidade}"))
    print("╚" + "═" * 62 + "╝")

# Testes abaixo!
# Pensei em brincar com o tkinter, mas essa integração com formatação
# Foi um pouco mais demorada do que imaginei. :/

# Exercício 01
print("╔" + "═" * 62 + "╗")
imc_0 = calcular_imc(70, 1.75)
print(fechar(f"IMC : {str(imc_0):<5}"))
imc_1 = calcular_imc(95, 1.70)
print(fechar(f"IMC : {str(imc_1):<5}"))
imc_2 = calcular_imc(-5, 1.70)
print(fechar(f"IMC : {str(imc_2):<5}"))
print("╚" + "═" * 62 + "╝")
print("")

# Exercício 02
print("╔" + "═" * 62 + "╗")
classif_0, alerta_0 = classificar_imc(imc_0)
print(fechar(f"Classificação : {classif_0+' '+alerta_0}"))
classif_1, alerta_1 = classificar_imc(imc_1)
print(fechar(f"Classificação : {classif_1+' '+alerta_1}"))
classif_2, alerta_2 = classificar_imc(22.9)
print(fechar(f"Classificação : {classif_2+' '+alerta_2}"))
classif_3, alerta_3 = classificar_imc(32.9)
print(fechar(f"Classificação : {classif_3+' '+alerta_3}"))
classif_4, alerta_4 = classificar_imc(27.3, False)
print(fechar(f"Classificação : {classif_4+' '+alerta_4}"))
print("╚" + "═" * 62 + "╝")
print()

# Exercício 03
emitir_ficha("Maria Souza", 34, 70, 1.75)
print()
emitir_ficha("João Pedro", 56, 95, 1.70)
print()

# Exercício 04
imcs_manha = [22.9, 32.9, 19.5, 27.3, 24.0, 35.1, 21.0, imc_0, imc_1]
relatorio_diario_clinica("Manhã", imcs_manha)
print()
relatorio_diario_clinica("Tarde", [])

# Exercício 5
emitir_ficha_completa("Lui",33,90,1.86,160,105)
emitir_ficha_completa("Carlos Andrade", 58, 95, 1.70, 185, 110)
emitir_ficha_completa("Carlos Andrade", 58, 95, 1.70, 185, 110)
