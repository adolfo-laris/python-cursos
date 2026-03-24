#Desafio 048: Faça um programa que calcule a SOMA entre todos os NÚMEROS ÍMPARES que são MULTIPLOS DE TRÊS e que se encontram no intervalo de 1 a 500.

a = 'Desafio 48'
print(':=^30'.format(a))

print('-=-' * 20)
print('a SOMA entre todos os NÚMEROS ÍMPARES que são MULTIPLOS DE TRÊS e que se encontram no intervalo de 1 a 500')
print('-=-' * 20)
s = 0
for c in range(0, 501):
	if c % 2 != 0:	
		if c % 3 == 0:
			print(c)
			s += c
print(f'A soma total é {s}')

