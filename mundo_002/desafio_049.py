#Desafio 049: Faça o DESAFIO 009, mostrando a TABUADA de números que o usuário escolher, só que agora, utilizando um laço for.

a = 'Desafio 049'
print('{:=^30}'.format(a))
from time import sleep
print('-=-' * 20)
print('TABUADA')
print('-=-' * 20)
sleep(1)

n = int(input('Digite a tabuada que deseja saber:	'))
print(f'Tabuada do {n}')
for c in range(0, 11):
	print(f'{c} X {n} = {c*n}')
	sleep(1)
print('FIM')
