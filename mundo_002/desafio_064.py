#Desafio 064: Crie um programa que leia VÁRIOS NÚMEROS inteiros pelo teclado. O programa só vai parar quando o usuário digitar o valor 999, que é a CONDIÇÃO DE PARADA. No final, mostre QUANTOS NÚMEROs foram digitados e qual foi a SOMA entre eles (desconsiderando o flag).

a = 'Desafio 064'
print('{:=^30}'.format(a))
n = x = i = 0

while n != 999:
	n = float(input('Digite um número:	'))
	if n == 999:
		print('999 is a Flag - FIM')
	elif n != 999:
		x = x + n
		i += 1
print(f'Foram digitados {i} números e a soma deles é {x}')
	



