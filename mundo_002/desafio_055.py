#Desafio 055: Faça um programa que leia o PESO de CINCO PESSOAS. No final, mostre qual foi o MAIOR e o MENOR peso lido.

a = 'DESAFIO 055'
print('{:=^30}'.format(a))
n = int(input('Quantas pessoas para a comparação?	'))
maior = 0
menor = 0
for i in range(1, n+1):
	peso = float(input(f'Peso da {i}° pessoa é:	'))
	if i == 1:
		maior = peso
		menor = peso
	else:
		if peso > maior:
			maior = peso
		if peso < menor:
			menor = peso
print(f'O maior peso lido é {maior} kg e o menor é {menor} kg')
