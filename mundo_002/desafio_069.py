#Desafio 069: Crie um programa que leia a IDADE de várias pessoas. A cada pessoa cadastrada, o programa devera perguntar se o ÚSUARIO quer ou não continuar. No final, mostre:
## a. quantas pessoas tem mais de 18 anos.
## b. quantos homens foram cadastrados.
## c. quantas mulheres tem mais de 20 anos.
a = 'Desafio 069'
print(f'{a:-^30}')
idade = cont = contI = contS = contM = 0
b = sexo = ' '
while True:
	cont += 1
	idade = int(input('Idade?	'))
	if idade >= 18:
		contI += 1
	while sexo not in 'MF':
		sexo = str(input('Sexo? [F/M]	')).upper()[0]
	if sexo == 'M':
		contS += 1
	if sexo == 'M' and idade >= 20:
		contM += 1
	while b not in 'SN'	
		b = str(input('Quer continuar? [S/N]		')).upper()[0]
	if b == 'N':
		break

print('Fim do cadastramento')
print(f'''Dos {cont} cadastros temos:
- {contI} pessoas maior ou igual a 18 anos;
- {contS} pessoas do sexo masculino;
- {contM} pessoas do sexo feminino e maior ou igual a 20 anos.''')
