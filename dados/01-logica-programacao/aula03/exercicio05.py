nota1 = float(input('Digite a primeira nota: '))
nota2 = float(input('Digite a segunda nota: '))
media = (nota1 + nota2) / 2

print(f'A média é: {media:.1f}')

match media:
    case _ if media >= 9:
        print('Aprovado com mérito')
    case _ if media >= 7:
        print('Aprovado')
    # case _ if media > 5 and media < 7:
    case _ if 5 < media < 7:
        print('Recuperação')
    case _ if media < 5:
        print('Reprovado')
