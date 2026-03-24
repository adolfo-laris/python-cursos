##Desafio 028: Escreva um programa que faça o computador 'pensar' em um numero inteiro entre 0 e 5 e peça para o usuario tentar descobrir qual foi o número escolhido pelo computador. O programa deverá escrever na tela se o usuario venceu ou perdeu.

a = 'Desafio 028'
print('{:=^50}'.format(a))
from time import sleep
import random
print('-=-'* 20)
print('Adivinha o numero que estou pensando.. (entre 0 e 5)')
print('-=-'* 20)
x = random.randint(1,5)
print('PROCESSANDO..')
sleep(4)
n = int(input('Que número você acha que é?	'))
sleep(1)
print(f'Dado que você escolheu o número {n} e o random deu {x}')
if x == n:
	print('Você acertou!')
else:
	print('Errou! Esta sem sorte..')

