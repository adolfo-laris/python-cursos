#Desafio 042: Refaça o DESAFIO 035 dos triangulo, acrescentando o recurso de mostrar que tipo de triangulo será formado: - Equilátero: todos os lados iguais; - Isósceles: dois lados iguais; - Escaleno: Todos os lados diferentes;

a = 'DESAFIO 042'
print('{:=^50}'.format(a))
print('-='*30)
print('Analisando se os seguimentos de reta formam um triangulo')
print('-='*30)

x = float(input('Qual o primeiro segmento de reta:	'))
y = float(input('Qual o segundo segmento de reta:	'))
z = float(input('Qual o terceiro segmento de reta:	'))

if x < y + z and y < z + x and z < x + y:
	print('Estes três seguimentos formam um triangulo')
	if x == y and x == z and y == z: # x == y == z
		print('O triangulo que será formado é o EQUILÁTERO!')
	elif x == y or x == z or y == z: 
		print('O triangulo que será formado é o ISÓSCELES!')
	else:	# x != y (diferente)
		print('Todos os lados são diferentes, logo triangulo ESCALENO!')				
else:
	print('Esses três seguimentos não formam um triangulo')
