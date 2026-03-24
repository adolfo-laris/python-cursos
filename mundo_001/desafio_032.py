##Desafio 032: Faça um programa que leia um ano qualquer e mostre se ele é bissexto.

a = 'DESAFIO 032'
print('{:=^50}'.format(a))

ano = int(input('Qual ano você esta?	'))
n1 = ano % 4
if n1 == 0:
	n2 = ano % 100
	if n2 == 0:
		n3 = ano % 400
		if n3 == 0:
			print(f'O ano {ano} é bissexto')
else:
	print(f'O ano {ano} não é bissexto')

#### uma outra forma de fazer é ###

# if ano % 4 == 0 and ano % 100 == 0 and ano % 400 == 0

### se quiser que a maquina saiba do ano que você esta é bissexto, peça para digitar 0 e importar uma biblioteca
### from datetime import date
### if ano == 0:
###	ano == date.today.year
