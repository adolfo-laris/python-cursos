#Desafio 046: Faça um programa que mostre na tela uma contagem REGRESSIVA para o estouro de fogos artificiais, indo de 10 até 0, com uma pausa de 1 segundo entre eles.

a = 'Desafio 046'
print('{:=^50}'.format(a))

from time import sleep

print('-=-' * 20)
print('CONTAGEM REGRASSIVA')
print('-=-' * 20)
sleep(2)

for c in range(10, 0, -1):
	print(c)
	sleep(1)
print('FELIZ ANO NOVO!')


