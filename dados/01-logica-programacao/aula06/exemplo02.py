nomes = ['João', 'Maria', 'José', 'Ana', 'Pedro']

procurar = input('Digite o nome a procurar: ')

for nome in nomes:
    if procurar == nome:
        print('Nome encontrado!')
        break
else:
    print('Nome não encontrado!')