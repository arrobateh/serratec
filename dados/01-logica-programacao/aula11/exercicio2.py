# # # Imprimir conteúdo do dicionário
#
# usuarios = {
#     'nome': '',
#     'idade': ''
# }
#
# def cadastrar (dicionario, nome, idade):
#     dicionario['nome'] = nome
#     dicionario['idade'] = idade
#
# def apresentar (dicionario):
#     print(f'Nome: {dicionario['nome']}')
#     print(f'Idade: {dicionario['idade']}')
#
# nome = input('Digite seu nome: ')
# idade = int(input('Digite sua idade: '))
#
# cadastrar(usuarios, nome, idade)
#
# apresentar(usuarios)
#
# # apresentar(nome = input('Digite seu nome: '), idade = int(input('Digite sua idade: ')))
#
# #
# # # Somar
# # numeros = [10, 40, 60]
# # def somar(a, b, c):
# #     return a + b + c
# #
# # print(somar(10, 40, 60))


# Separar elementos de uma lista em várias listas

dados = ['Maria', 'Jorge', 'Pedro', 12, 15, 19, 'Petropolis', 'Guapimirim', 'Mage']

nomes = dados[0:3]
idade = dados[3:6]
cidade = dados[6:9]

pessoas = list(zip(nomes, idade, cidade))
print(pessoas)