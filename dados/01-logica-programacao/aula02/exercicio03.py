import locale

locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')

horas_trabalhadas = int(input('Digite o numero de horas trabalhadas no ano: '))
horas_extras = int(input('Digite o numero de horas extras trabalhadas no ano: '))

valor_hora = 10
valor_hora_extra = 15

salario = (horas_trabalhadas * valor_hora) + (valor_hora_extra * valor_hora_extra)

# print (f'O seu salário anual é: R$ {salario:.2f}')
# print (f'O seu salário anual é: R$ {locale.currency(salario)}')
# print ('O seu salário anual é: R$ {:.2f}'.format(salario))
# print ('O seu salário anual é: R$', salario)
# print ('O seu salário anual é:', locale.currency(salario))
print (salario)