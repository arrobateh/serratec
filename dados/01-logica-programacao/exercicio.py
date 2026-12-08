# Exercicio sobre dicionarios

#1 - Analise a tupla
numero = (12, 7, 25, 8, 42, 15, 30, 3, 18, 21)

#Fazer um programa que informe:
#1 - Quantidade de Elementos
print(f'O total de elementos é: {len(numero)}')

#2 - Maior e Menor Elemento
print(f'O maior elemento é: {max(numero)}')
print(f'O menor elemento é: {min(numero)}')

#3 - Soma dos Elementos
total = sum(numero)
print(f'A soma dos elementos é: {total}')

#4 - Média dos Elementos
media = total / len(numero)
print(f'A média dos elementos é: {media}')

#5 - Quantidade de números pares
pares = len([num for num in numero if num % 2 == 0])
print(f'A quantidade de numeros pares é: {pares}')

#6 - Quantidade de números ímpares
impares = len([num for num in numero if num % 2 != 0])
print(f'A quantidade de numeros impares é: {impares}')

#7 - Quantidade de números maiores que 20
maiores_que_20 = len([num for num in numero if num > 20])
print(f'A quantidade de numeros maiores que 20 é: {maiores_que_20}')

#8 - Quantidade de números menores que 10
menores_que_10 = len([num for num in numero if num < 10])
print(f'A quantidade de numeros menores que 10 é: {menores_que_10}')

