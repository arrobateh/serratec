while True:
    entrada = input("Digite um número: ")

    try:
        numero = int(entrada)
    except ValueError:
        print("Digite um número inteiro!")
        continue

    if numero == 0:
        break

    print("Número diferente de zero! Digite 0 para sair.")

print("Fim do programa!")