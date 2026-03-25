#desafio_74
'''
Crie um programa que vai gerar cinco numeros aleatorios e colocar em uma tupla.
Depois disso, mostre a listagem de numeros gerados e tambem indique o menor, o maior que estao na tupla.
'''
import random

tupla = (random.randint(1, 100), random.randint(1, 100),
         random.randint(1, 100), random.randint(1, 100),
         random.randint(1, 100))

print(f'Os numeros aleatorios sao: {tupla}')
print(f'O menor numero e: {min(tupla)}')
print(f'O maior numero e: {max(tupla)}')



