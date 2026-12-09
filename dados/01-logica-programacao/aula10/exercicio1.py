# # Exercicios
#
# def imprimir_repetido():
#     for i in range(1, n + 1):
#         print(" ".join([str(i)] * i))
#
# while True:
#     try:
#         n = int(input("Digite um número inteiro positivo: "))
#         if n > 0:
#             imprimir_repetido()
#             break
#         print("O número precisa ser maior que zero.")
#     except ValueError:
#         print("O valor informado não é um número inteiro.")
#
# def imprimir_sequencia():
#     for i in range(1, n + 1):
#         linha = " ".join(str(j) for j in range(1, i + 1))
#         print(linha)
#
# while True:
#     try:
#         n = int(input("Digite um número inteiro positivo: "))
#         if n > 0:
#             imprimir_sequencia()
#             break
#         print("O número precisa ser maior que zero.")
#     except ValueError:
#         print("O valor informado não é um número inteiro.")

def ler_inteiro_positivo():
    while True:
        try:
            n = int(input('Digite um numero inteiro positivo: '))
            if n > 0:
                return n
            print('\nERROR: O numeoro precisa ser maior que zero\n')
        except ValueError:
            print('\nERROR: O valor informado não é um número inteiro.\n')

def imprimir_repetido():
    for i in range(1, n + 1):
        print(" ".join([str(i)] * i))

def imprimir_sequencia():
    for i in range(1, n + 1):
        linha = " ".join(str(j) for j in range(1, i + 1))
        print(linha)

menu = """ ===== MENU =====
1 - Imprimir repetido
2 - Imprimir sequencia
"""

while True:
    print(menu)
    try:
        opcao = int(input('Digite uma opção: '))
    except:
        print('\nERROR: Opção inválida.\n')
        continue

    match opcao:
        case 1:
            print('Opção 1 escolhida.\n')
            n = ler_inteiro_positivo()
            imprimir_repetido()
            break
        case 2:
            print('Opção 2 escolhida.\n')
            n = ler_inteiro_positivo()
            imprimir_sequencia()
            break
        case _ :
            print('\nERROR: Opção inválida!')