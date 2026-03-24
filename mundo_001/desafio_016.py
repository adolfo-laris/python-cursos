#Desafio 16: Crie um programa que leia um número Real qualquer pelo teclado e mostre na sua porção Inteira. Ex: Digite um número: 6.127. O número 6.127 tem a parte inteira 6.

from math import trunc
a = 'Desafio 016'
print('{:=^50}'.format(a))

n = float(input('Digite um número: '))
print(f'O numero é {n} tem a parte inteira {trunc(n)}')
