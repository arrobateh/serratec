#Criar um programa em Python utilizando um dicionário abaixo para armazenar os livros,
#seus autores e os anos de publicação

import os

biblioteca = {
    "Use a Cabeça Java": {
        "autor": "Kathy Sierra",
        "ano": 2002,
        "status": "Disponível"
    },
    "O Pequeno Príncipe": {
        "autor": "Antoine de Saint-Exupéry",
        "ano": 1943,
        "status": "Disponível"
    },
    "A Culpa é das Estrelas": {
        "autor": "John Green",
        "ano": 2012,
        "status": "Disponível"
    },
    "1984": {
        "autor": "George Orwell",
        "ano": 1949,
        "status": "Disponível"
    },
    "Extraordinário": {
        "autor": "R. J. Palacio",
        "ano": 2012,
        "status": "Disponível"
    }
}


def limpar_tela():
    if os.environ.get("TERM"):
        os.system("clear")
    else:
        print("\033[2J\033[H", end="", flush=True)

# #Exibir todos os livros cadastrados
# for livro, detalhes in biblioteca.items():
#     print(f"Livro: {livro}")
#     print(f"Autor: {detalhes['autor']}")
#     print(f"Ano: {detalhes['ano']}")
#     print(f"Status: {detalhes['status']}")
#     print()
#
# #Pesquisar um livro pelo titulo
# titulo_pesquisa = input("Digite o título do livro que deseja pesquisar: ")
# if titulo_pesquisa in biblioteca:
#     print(f"Detalhes do livro '{titulo_pesquisa}':")
#     print(f"Autor: {biblioteca[titulo_pesquisa]['autor']}")
#     print(f"Ano: {biblioteca[titulo_pesquisa]['ano']}")
#     print(f"Status: {biblioteca[titulo_pesquisa]['status']}")
# else:
#     print(f"Livro '{titulo_pesquisa}' não encontrado na biblioteca.")
#
# #Cadastrar um novo livro na biblioteca
# new = {
#     "titulo": input("Digite o título do novo livro: "),
#     "autor": input("Digite o autor do novo livro: "),
#     "ano": int(input("Digite o ano de publicação do novo livro: ")),
#     "status": "Disponível"
# }
# biblioteca[new["titulo"]] = new
# print(f"Biblioteca atualizada: {biblioteca}")

# #Alterar o autor de um livro cadastrado
# titulo_alteracao = input("Digite o título do livro que deseja alterar o autor: ")
# if titulo_alteracao in biblioteca:
#     novo_autor = input("Digite o novo autor do livro: ")
#     biblioteca[titulo_alteracao]["autor"] = novo_autor
#     print(f"O autor do livro '{titulo_alteracao}' foi alterado para '{novo_autor}'.")
# else:
#     print(f"Livro '{titulo_alteracao}' não encontrado na biblioteca.")

# #Exluir um livro da biblioteca
# titulo_exclusao = input("Digite o título do livro que deseja excluir: ")
# if titulo_exclusao in biblioteca:
#     del biblioteca[titulo_exclusao]
#     print(f"Livro '{titulo_exclusao}' excluído da biblioteca.")
# else:
#     print(f"Livro '{titulo_exclusao}' não encontrado na biblioteca.")

# #Exibir a quantidade total de livros cadastrados
# total_books = len(biblioteca)
# print(f'O total de livros cadastrador é: {total_books}')


menu = """===== MENU =====
0 - Fechar o sistema
1 - Exibir todos os livros
2 - Pesquisar um livro
3 - Cadastrar um novo livro
4 - Alterar o autor de um livro
5 - Excluir um livro
6 - Exibir a quantidade total de livros cadastrados"""


while True:
    print(menu)
    option = input("Digite a opção desejada: ")
    match option:
        case "1":
            for livro, detalhes in biblioteca.items():
                print(f"Livro: {livro}")
                print(f"Autor: {detalhes['autor']}")
                print(f"Ano: {detalhes['ano']}")
                print(f"Status: {detalhes['status']}")
                print()

        case "2":
            titulo_pesquisa = input("Digite o título do livro que deseja pesquisar: ")
            if titulo_pesquisa in biblioteca:
                print(f"Livro: {titulo_pesquisa}")
                print(f"Autor: {biblioteca[titulo_pesquisa]['autor']}")
                print(f"Ano: {biblioteca[titulo_pesquisa]['ano']}")
                print(f"Status: {biblioteca[titulo_pesquisa]['status']}")
            else:
                print(f"Livro '{titulo_pesquisa}' não encontrado na biblioteca.")
        case "3":
            new = {
                "titulo": input("Digite o título do novo livro: "),
                "autor": input("Digite o autor do novo livro: "),
                "ano": int(input("Digite o ano de publicação do novo livro: ")),
                "status": "Disponível"
            }
            biblioteca[new["titulo"]] = new
            # print(f"Novo livro '{new['titulo']}' adicionado à biblioteca.")
            # imprimir biblioteca com titulos um abaixo do outro
            print(*biblioteca.keys(), sep="\n")

        case "4":
            print(f'Titulos disponíveis: {list(biblioteca.keys())}')
            titulo_alteracao = input("Digite o título do livro que deseja alterar o autor: ")
            if titulo_alteracao in biblioteca:
                novo_autor = input("Digite o novo autor do livro: ")
                biblioteca[titulo_alteracao]["autor"] = novo_autor
                print(f"O autor do livro '{titulo_alteracao}' foi alterado para '{novo_autor}'.")
            else:
                print(f"Livro '{titulo_alteracao}' não encontrado na biblioteca.")
        case "5":
            print(f'Titulos disponíveis: {list(biblioteca.keys())}')
            titulo_exclusao = input("Digite o título do livro que deseja excluir: ")
            if titulo_exclusao in biblioteca:
                del biblioteca[titulo_exclusao]
                print(f"Livro '{titulo_exclusao}' excluído da biblioteca.")
            else:
                print(f"Livro '{titulo_exclusao}' não encontrado na biblioteca.")
        case "6":
            total_books = len(biblioteca)
            print(f'O total de livros cadastrador é: {total_books}')
        case "0":
            break
        case _ :
            print("Opção inválida. Por favor, escolha uma opção válida.")
            print('Tente novamente')
            continue