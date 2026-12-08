# # # Exercicio
# # # Leitura de dados de uma eleição
# # # Qualquer opção diferente deve anular o voto
# # # 1 - Mario
# # # 2 - Kratos
# # # 3 - Branco
# # # 0 - Encerrar votação
# # # Ao final exibir o total de votos e o percentual de voto de todos os candidatos
# #
# # votos = {
# #     "Mario": 0,
# #     "Kratos": 0,
# #     "Branco": 0,
# #     "Nulo": 0
# # }
# #
# # while True:
# #     opcao = input(
# #         "Vote: 1 - Mario | 2 - Kratos | 3 - Branco | 0 - Encerrar: "
# #     )
# #
# #     if opcao == "0":
# #         break
# #     elif opcao == "1":
# #         votos["Mario"] += 1
# #     elif opcao == "2":
# #         votos["Kratos"] += 1
# #     elif opcao == "3":
# #         votos["Branco"] += 1
# #     else:
# #         votos["Nulo"] += 1
# #
# # total_votos = sum(votos.values())
# #
# # print(f"\nTotal de votos: {total_votos}")
# #
# # if total_votos > 0:
# #     for nome, quantidade in votos.items():
# #         percentual = quantidade / total_votos * 100
# #         print(f"{nome}: {quantidade} voto(s) — {percentual:.1f}%")
# # else:
# #     print("Nenhum voto foi registrado.")
#
candidato_01 = 0
candidato_02 = 0
branco = 0
nulo = 0

while True:
    opcao = input(
        "Vote: 1 - Mario | 2 - Kratos | 3 - Branco | 0 - Encerrar: "
    )

    if opcao == "0":
        break
    elif opcao == "1":
        candidato_01 += 1
    elif opcao == "2":
        candidato_02 += 1
    elif opcao == "3":
        branco += 1
    else:
        nulo += 1

total_votos = candidato_01 + candidato_02 + branco + nulo

if total_votos > 0:
    print("\nPercentual do total de votos:")
    print(f"Candidato 01: {candidato_01 / total_votos * 100:.1f}%")
    print(f"Candidato 02: {candidato_02 / total_votos * 100:.1f}%")
    print(f"Branco: {branco / total_votos * 100:.1f}%")
    print(f"Nulo: {nulo / total_votos * 100:.1f}%")

total_validos = total_votos - nulo

if total_validos > 0:
    print("\nPercentual dos votos não nulos:")
    print(f"Candidato 01: {candidato_01 / total_validos * 100:.1f}%")
    print(f"Candidato 02: {candidato_02 / total_validos * 100:.1f}%")
    print(f"Branco: {branco / total_validos * 100:.1f}%")
else:
    print("\nNenhum voto não nulo foi registrado.")