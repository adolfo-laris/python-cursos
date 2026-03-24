#Desafio 041: A confederação Nacional de natação precisa de um programa que leia o ano de nascimento de um atleta e mostre sua categoria, de acordo com a idade: - Até *9 anos: MINIM*; - Até *14 anos: INFANTIL*; Até *19 anos: JUNIOR*; - Até *20 anos: SÊNIOR*; - Acima: MASTER

a = 'DESAFIO 030'
print('{:=^50}'.format(a))

print('-=-' * 20)
print('CONFERENCIA NACIONAL DE NATAÇÃO')
print('-=-' * 20)

nascimento = int(input('Ano de nascimento:	'))
atual = int(input('Ano atual:	'))

idade = atual - nascimento

if idade > 20:
	print(f'A idade é {idade} anos, categoria MASTER!')
elif idade == 20:
	print(f'A idade é {idade} anos, categoria SÊNIOR!')
elif idade < 20 and idade > 14:
	print(f'A idade é {idade} anos, categoria JUNIOR!')
elif idade <= 14 and idade > 9:
	print(f'A idade é {idade} anos, categoria INFANTIL!')
else:
	print(f'A idade é {idade} anos, categoria MIRIM!')

