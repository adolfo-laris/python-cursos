#Desafio 062: Melhore o DESÁFIO 061, perguntando para o usuário se ele quer mostrar mais alguns termos. O programa encerra quando ele disser que quer 0 TERMOS.

a = 'Desafio 061'
print('{:=^}'.format(a))

PrimTermo = float(input('Digite o primeiro termo da PA:		'))
razao = float(input('Digite a razão da PA:	'))
pa = PrimTermo
n = 1
x = int(input('Quantos termos você quer?	'))
y = 1
while n <= x:
	print(f'{pa}', end=' , ')
	pa += razao
	n += 1
	if n == x:
		y = int(input('Deseja mais quantos termos?	'))
		x = x + y
		if y == 0:
			n = x + 1
			print('FIM')
	
