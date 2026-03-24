#Desafio 045: Crie um programa que faça o computador jogar *Jokenpô* com você.

a = 'DESAFIO 045'
print('{:=^50}'.format(a))
print('-=-' * 20)
print('PREPARADO(A)?')
print('-=-' * 20)
import random
from time import sleep
itens = ('Pedra', 'Papel', 'Tesoura')
computador = random.randint(0, 2)
jogador = int(input(''' Suas opções:
	[0] PEDRA
	[1] PAPEL
	[2] TESOURA
	Qual é sua jogada?:	'''))
print('JO')
sleep(1)
print('KEN')
sleep(1)
print('PÔ!!!!!!!!!!!!!!!')

print('-' * 20)
print(f'O computador jogou: {itens[computador]}')
print(f'Você jogou: {itens[jogador]}')
print('-' * 20)

if computador == 0: #pedra
	if jogador == 0:
		print('EMPATE!')
	if jogador == 1:
		print('Papel ganhada pedra, você GANHOU!')
	if jogador == 2:
		print('Pedra ganha da tesoura, você PERDEU!')
elif computador == 1: # papel
	if jogador == 0:
		print('Papel ganhada pedra, você GANHOU!')
	if jogador == 1:
		print('EMPATE!')	
	if jogador == 2:
		print('Tesoura ganha do papel, você PERDEU!')
elif computador == 2: #tesoura
	if jogador == 0:
		print('Pedra ganha da tesoura, você GANHOU!')
	if jogador == 1:
		print('Tesoura ganha do papel, você PERDEU!')	
	if jogador == 2:
		print('EMPATE!')
else:
	print('ERROR!')

