# Desempacotamento
pessoa = ['Jorge', 18, 'Programador', 'Java', 'Livro']

a, *b = pessoa
*c, d = pessoa
e, f, *g = pessoa
j, *k, l, m = pessoa

print(j)