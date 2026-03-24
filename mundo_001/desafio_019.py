#Desafio 19: Um professor quer sortear um dos seus quatro alunos para apagar o quadro. Faça um programa que ajude ele, lendo o nome deles e escrevendo o nome escolhido.

import random

a = 'Desafio 019'
print('{:=^50}'.format(a))

a = input('Insira o primeiro aluno: ')
b = input('Insira o segundo aluno: ')
c = input('Insira o terceiro aluno: ')
d = input('Insira o quarto aluno: ')
lista = [a, b, c, d]

print(f'O aluno esolhido é {random.choice(lista)}')
