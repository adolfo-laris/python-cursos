#Desafio 068: Faça um programa que jogue PAR OU IMPAR com o computador. O jogo só será interrompido quando o jogador PERDER, mostrando o total de vitórias consecutivas que ele conquistou no final do jogo.

a = 'Desafio 068'
print(f'{a:=^30}')
from time import sleep
import random

print(f'Vamos brincar de PAR ou IMPAR ?')
sleep(2)
cont = 1
while True:
	escolha = str(input('PAR ou IMPAR?	')).rstrip().lstrip().upper()
	sleep(1)
	if escolha == 'PAR' or escolha == 'IMPAR':
		x = int(input('Digite um número (inteiro):	'))
		y = random.randint(0,10)
		if (x + y) % 2 == 0:
			i = 'PAR'
		else:
			i = 'IMPAR'
		if escolha == i:
			break
		print(f'GANHEI!!! Eu joguei {y}. Tente novamente.. ')
		cont += 1
	else:
		print('Não entendi, digite novamente!')
print(f'Você escolheu {escolha} e jogou {x} e o eu joguei {y}')
print('VOCÊ GANHOU!')
sleep(1)
print(f'Com {cont} jogadas')


