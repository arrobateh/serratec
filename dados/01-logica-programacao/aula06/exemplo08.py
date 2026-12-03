paises = ['Brasil', 'Argentina', 'Uruguai']

pais = input('Digite o nome do pais: ')

if pais in paises:
    print('O pais já está na lista')
else:
    print('O pais não está na lista')
    paises.append(pais)
    print("Adicionado")

print(paises)
