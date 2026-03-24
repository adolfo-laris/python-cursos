#Desafio 051: Desenvolva um programa que leia o PRIMEIRO TERMO e a RAZÃO de uma PA. No final, mostre os 10 primeiros termos dessa progressão.

a = 'Desafio 051'
print('{:=^20}'.format(a))

n = int(input('Digite o primeiro número de uma PA:	'))
r = int(input('Digite a razão da PA:	'))

for c in range( n, r*10, r):
	print(c)
print('FIM')
