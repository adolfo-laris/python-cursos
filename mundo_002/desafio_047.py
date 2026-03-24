#Desafio 047: Crie um programa que mostre na tela todos os números pares que estão no intervalo entre 1 e 50.

a = 'Desafio 047'
print('{:=^50}'.format(a))
from time import sleep
print('-=-' * 20)
print('Números pares de 0 a 50')
print('-=-' * 20)

for c in range( 0, 51, 2):
	print(c, end=' ')
	sleep(1)
print('FIM!')
