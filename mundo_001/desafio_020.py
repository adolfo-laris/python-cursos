#Desafio 20: O mesmo professor do desafio anterior quer sortear a ordem de apresentação de trabalhos dos alunos. Faça um programa que leia o nome dos quatro alunos e mostre a ordem sorteada.

import random

a = 'Desafio 019'
print('{:=^50}'.format(a))

a = input('Insira o nome primeiro aluno: ')
b = input('Insira o nome segundo aluno: ')
c = input('Insira o nome terceiro aluno: ')
d = input('Insira o nome quarto aluno: ')
lista = [a, b, c, d]
random.shuffle(lista)
print(f'A ordem dos alunos é {lista}')
