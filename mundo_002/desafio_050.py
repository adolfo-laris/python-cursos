#Desafio 050: Desenvolva um programa que leia SEIS NÚMEROS INTEIROS e mostre a soma apenas daqueles que forem PARES. Se o valor digitado for IMPAR, desconsidere-o.

a = 'Desafio 050'
print('{:=^30}'.format(a))
s = 0
for c in range(0,6):
	n = int(input('Digite um número inteiro:	'))
	if n % 2 == 0:
		print(f'{n} é par')
		s += n
	else:
		print(f'{n} é impar')
print(f'A soma dos pares da {s}')
