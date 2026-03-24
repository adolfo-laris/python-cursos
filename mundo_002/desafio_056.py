#desafio 056: Desenvolva um programa que leia o nome, idade e sexo de 4 pessoas. No final do programa, mostre: a média de idade do grupo, qual é o nome do homem mais velho e quantas mulheres têm menos de 20 anos.
#	mostre:
# - média de idade do grupo
# - Qual o nome do homem mais velho
# - Quantas mulheres tem menos de 20 anos

a = 'DESAFIO 056'
print('{:=^30}'.format(a))
n = int(input('Quantas pessoas para a analise?		'))

somaidade = 0
mediaidade = 0
maioridadehomem = 0
nomevelho = 0
totmulher = 0
for i in range(1, n+1):
	print(f'------ {i}° pessoa -------')
	nome = str(input('Nome:	')).strip()
	idade = int(input('Idade:	'))
	sexo = str(input('''[F]: Feminino ou [M]: Masculino		''')).strip()
	somaidade += idade
	if i == 1 and sexo in 'Mm':
		maioridadehomem = idade
		nomevelho = nome
	if sexo in 'Mm' and idade > maioridadehomem:
		maioridadehomem = idade
		nomevelho = nome
	if sexo in 'Ff' and idade < 20:
		totmulher += 1

mediaidade = somaidade / n
print(f'A média de idade do grupo é {mediaidade:.f} anos')
print(f'O homem mais velho tem {maioridadehomem} e se chama {nomevelho}')
print(f'Ao todo são {totmulher} com menos de 20 anos')

