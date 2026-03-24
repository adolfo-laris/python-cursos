#Desafio 057: Faça um programa que leia o SEXO de uma pessoa, mas só aceite os valores 'M' ou 'F'. Caso esteja errado, faça a digitação novamente até ter um valor correto.

a = 'Desafio 057'
print('{:=^}'.format(a))
n = ''
sexo = 0
while n != 0:	
	n = str(input('Digite o seu sexo [F/M]:	')).strip().upper()[0]
	if n == 'M' or n == 'F':
		sexo = n
		n = 0
	else:
		print('ERROR! Digite novamente..')
print(f'Seu sexo é {sexo}.')
