##Desafio 030: Crie um programa que leia um número inteiro e mostre se ele é PAR ou IMPAR.

a = 'DESAFIO 030'
print('{:=^50}'.format(a))

n = int(input('Digite um número inteiro:	'))
resto = n % 2
if resto == 0:
	print(f'O número {n} é par')
else:
	print(f'O número {n} é impar')


