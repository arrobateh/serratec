# Converter horário para formato de 12 horas
def ler_inteiro(mensagem, minimo, maximo):
    while True:
        try:
            valor = int(input(mensagem))
            if minimo <= valor <= maximo:
                return valor
            print(f'\nDigite um valor entre {minimo} e {maximo}.\n')
        except ValueError:
            print('\nERROR: O valor informado não é um número inteiro.\n')

def converter_hora(hora):
    if hora == 0:
        return 12, 'A'
    elif hora < 12:
        return hora, 'A'
    elif hora == 12:
        return 12, 'P'
    else:
        return hora - 12, 'P'

def exibir_hora(hora, minuto, periodo):
    sufixo = 'A.M.' if periodo == 'A' else 'P.M.'
    print(f'{hora}:{minuto:02d} {sufixo}')

while True:
    hora = ler_inteiro('Digite a hora (0 a 23): ', 0, 23)
    minuto = ler_inteiro('Digite os minutos (0 a 59): ', 0, 59)

    hora_convertida, periodo = converter_hora(hora)
    exibir_hora(hora_convertida, minuto, periodo)

    while True:
        continuar = input('\nDeseja converter outro horário? (S/N): ').strip().upper()
        if continuar in ('S', 'N'):
            break
        print('\nERROR: O valor informado não é válido.')
    if continuar == "N":
        print('Programa encerrado.')
        break
