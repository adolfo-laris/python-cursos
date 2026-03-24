#Desafio 061: Refaça o DESAFIO 051, lendo o PRIMEIRO TERMO e a RAZÃO de uma PA, mostrando os 10 PRIMEIROS TERMOS  da progressão usando a estrutura WHILE.

a = 'Desafio 061'
print('{:=^}'.format(a))

PrimTermo = float(input('Digite o primeiro termo da PA:		'))
razao = float(input('Digite a razão da PA:	'))
pa = PrimTermo
n = 1
x = 10
while n <= x:
	print(f'{pa}', end=' , ')
	pa += razao
	n += 1
print('FIM')
	
	
		

