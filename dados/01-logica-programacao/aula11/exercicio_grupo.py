# Algoritimo para reserva de assentos
# 0 significa vago
# 1 significa ocupado
# A sala contém 10 filas com 12 assentos
# Cada assento vale R$ 25,00

#Definição das filas e assentos
assentos = {
    "Fila 1": [0] * 12,
    "Fila 2": [0] * 12,
    "Fila 3": [0] * 12,
    "Fila 4": [0] * 12,
    "Fila 5": [0] * 12,
    "Fila 6": [0] * 12,
    "Fila 7": [0] * 12,
    "Fila 8": [0] * 12,
    "Fila 9": [0] * 12,
    "Fila 10": [0] * 12,
}

# Função para imprimir uma fila abaixo da outra com os assentos disponiveis e reservados
def imprimir_assentos():
    for fila in assentos:
        print(f'{fila} | Assentos: {assentos[fila]}')
        print()

# Função para selecionar assento
def selecionar_assento():

    # Enquanto for "TRUE" o ciclo continua
    while True:
        imprimir_assentos()

        # Faz um tratamento de erro caso o input não seja um número inteiro
        try:
            num_fila = int(input('Selecione a fila | 1 a 10: '))

        # Se o input não for um número inteiro, o programa irá imprimir uma mensagem de erro e continuar o ciclo
        except ValueError:
            print("\nFila inválida. Tente novamente.\n")
            continue

        # Se o input for menor que zero, encerra a função e retorna "FALSE"
        if num_fila < 0:
            return False

        # Se o input for menor que 1 ou maior que 10, o programa irá imprimir uma mensagem de erro e continuar o ciclo
        if num_fila < 1 or num_fila > 10:
            print("\nFila inválida. Tente novamente.\n")
            continue

        # Faz um tratamento de erro caso o input não seja um número inteiro
        try:
            num_assento = int(input('Selecione o assento | 1 a 12: '))

        # Se o input não for um número inteiro, o programa irá imprimir uma mensagem de erro e continuar o ciclo
        except ValueError:
            print("\nAssento inválido. Tente novamente.\n")
            continue

        # Se o input for menor que zero, encerra a função e retorna "FALSE"
        if num_assento < 0:
            return False

        # Se o input for menor que 1 ou maior que 12, o programa irá imprimir uma mensagem de erro e continuar o ciclo
        if num_assento < 1 or num_assento > 12:
            print("\nAssento inválido. Tente novamente.\n")
            continue

        # Converte o número da fila para o formato da chave do dicionário
        chave_fila = f"Fila {num_fila}"
        # Ajusta o indice do assento subtraindo -1 do valor do input
        # Isso é feito porque em Python, os índices de lista começam em 0
        # Como os assentos começam em 1, isso é necessário para que o programa possa acessar o índice correto do assento
        indice_assento = num_assento - 1

        # Se o input for válido, o programa irá verificar se o assento está disponível
        # Como funciona a lógica: se o valor de 'chave_fila' estiver em 'assentos' e o índice do assento estiver entre
        # 0 e 11, o programa irá verificar se o assento está disponível
        if chave_fila in assentos and 0 <= indice_assento < 12:

            # Aqui o programa verifica se o assento está disponível
            # Caso esteja disponível, o programa irá reservar o assento e imprimir uma mensagem de sucesso
            if assentos[chave_fila][indice_assento] == 0:
                assentos[chave_fila][indice_assento] = 1
                print(f"\nAssento {num_assento} da {chave_fila} reservado! Valor: R$ 25,00\n")
                return True
            else:
                # Se o assento não estiver disponível, o programa irá imprimir uma mensagem de erro e pedir para o
                # usuário escolher outro assento
                print("\nEsse assento já está ocupado. Escolha outro.\n")
                continue
        else:
            # Se o input não for válido o programa avisa ao usuário e pede para escolher novamente
            print("\nFila ou assento inválido. Tente novamente.\n")
            continue

# Iniciar o programa
# Aqui é o loop principal do programa, que irá executar até que o usuário decida encerrar o programa
# Foi declarada a variável 'continuar' para controlar o loop principal do programa
# A variável 'continuar' recebe o valor "TRUE" enquanto a função 'selecionar_assento' retornar "TRUE"
# Se a função 'selecionar_assento' retornar "FALSE", a variável 'continuar' recebe o valor "FALSE",
# logo o programa encerra
while True:
    continuar = selecionar_assento()
    if not continuar:
        print('Programa encerrado!')
        break

# Função para exibir a quantidade e o percentual de assentos reservados e não reservados
def exibir_assentos_reservados():
    # Soma o tamanho (len) de cada lista de fila para descobrir o total de assentos da sala
    total_assentos = sum(len(fila) for fila in assentos.values())
    # Soma todos os valores de cada fila (como ocupado = 1 e vago = 0, a soma dá o total de reservados)
    assentos_reservados = sum(sum(fila) for fila in assentos.values())
    # Calcular o total de assentos não reservados
    assentos_nao_reservados = total_assentos - assentos_reservados

    # Exibe os resultados formatados com duas casas decimais (:.2f)
    print(f"\nQuantidade de assentos reservados: {assentos_reservados}")
    print(f"Percentual de assentos reservados: {assentos_reservados / total_assentos * 100:.2f}%")
    print(f"Quantidade de assentos não reservados: {assentos_nao_reservados}")
    print(f"Percentual de assentos não reservados: {assentos_nao_reservados / total_assentos * 100:.2f}%\n")

exibir_assentos_reservados()

# Função para exibir o total arrecadado
def exibir_total_arrecadado():
    # Multiplica a quantidade de assentos ocupados de cada fila por R$ 25,00 e soma tudo
    total = sum(sum(fila) * 25 for fila in assentos.values())
    print(f"\nTotal arrecadado: R$ {total:.2f}\n")

exibir_total_arrecadado()

