##Desafio 033: Faça um programa que leia três numeros e mostre qual é o MAIOR e qual é o MENOR.

a = 'DESAFIO 33'
print('{:=^50}'.format(a))

x = float(input('Digite um número:	'))
y = float(input('Digite um segundo número:	'))
z = float(input('Digite um terceiro número:	'))

if x > y:
	if x > z:
		maior = x
else:
	if y > z:
		maior = y
if z > x:
	if z > y:
		maior = z
if x < y:
	if x < z:
		menor = x
else:
	if y < z:
		menor = y
if z < x:
	if z < y:
		menor = z
print(f'Dado os números {x}, {y} e {z}, o maior é {maior} e o menor é {menor}')
	
