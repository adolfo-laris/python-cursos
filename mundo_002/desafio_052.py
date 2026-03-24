#Desafio 052: Faça um programa que leia um NÚMERO INTEIRO e diga se ele é ou não um NÚMERO PRIMO.

a = 'Desafio 052'
print('{:=^20}'.format(a))

n = int(input('Digite um número inteiro:	'))
#print('Os números 1, 2, 3, 5 e 7 são números primos')
for i in range(1, n):
	if i % 2 != 0 and i % 3 != 0 and i % 5 !=0 and i % 7 !=0:
		print(f'{i}')
	elif i == 1 or i == 2 or i == 3 or i == 5 or i == 7:
		print(f'{i}')
		 
	
