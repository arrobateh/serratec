n1 = int(input('Digite o primeiro valor: '))
n2 = int(input('Digite o segundo valor: '))

print('\nMENU\n')
print('1 - SOMA')
print('2 - SUBISTRAÇÃO')
print('3 - MULTIPLICAÇÃO')
print('4 - DIVISÃO')


opcao = int(input('Digite uma opção: '))

match opcao:
    case 1:
        total = n1 + n2
        print(f'A soma entre {n1} e {n2} é {total}')
    case 2:
        total = n1 - n2
        print(f'A diferença entre {n1} e {n2} é {total}')
    case 3:
        total = n1 * n2
        print(f'A multiplicação entre {n1} e {n2} é {total}')
    case 4:
        total = n1 / n2
        print(f'A divisão entre {n1} e {n2} é {total}')