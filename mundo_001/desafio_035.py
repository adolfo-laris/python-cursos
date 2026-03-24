##Desafio 035: Desenvolva um programa que leia o comprimento de três retas e diga ao usuario se elas podem ou não formar um triangulo.

a = 'DESAFIO 035'
print('{:=^50}'.format(a))
print('-='*30)
print('Analisando se os seguimentos de reta formam um triangulo')
print('-='*30)

x = float(input('Qual o primeiro segmento de reta:	'))
y = float(input('Qual o segundo segmento de reta:	'))
z = float(input('Qual o terceiro segmento de reta:	'))

if x < y + z and y < z + x and z = x + y:
	print('Estes três seguimentos formam um triangulo')
else:
	print('Esses três seguimentos não formam um triangulo')
