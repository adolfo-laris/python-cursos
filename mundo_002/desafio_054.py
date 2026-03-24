#Desafio 054: Crie um programa que leia o ANO DE NASCIMENTO de SETE PESSOAS. No final mostre quantas pessoas ainda não atingiram a maioridade e quantas jã são maiores. (considere 21 anos)

a = 'Desafio 054'
print('{:=^20}'.format(a))

from datetime import date
atual = date.today().year
y = 0
j = 0
n = int(input('Quantas pssoas são?	'))

for i in range(0, n):
	x = int(input('Digite o ano de nascimento:	'))
	if atual - x >= 21:
		y += 1
	else:
		j += 1
print(f'Dado as datas, temos {y} pessoas MAIORES de idade e {j} MENORES de idade.')

