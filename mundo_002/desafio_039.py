#Desafio 039: Faça um programa que leia o ano de nascimento de um jovem e informe, de acordo com a idade: - Se ele *ainda vai se alistar* ao serviço militar; - Se é a *hora de se alistar*; - Se já *passou do tempo* do alistamento. Seu programa também deverá mostrar o tempo que falta ou que passou do prazo.

a = 'DESAFIO 039'
print('{:=^50}'.format(a))

print('-=-' * 30)
print('Alistamento')
print('-=-' *30)

nascimento = int(input('Digite o ano de nascimento:	'))
atual = int(input('Digite o ano atual:	'))

idade = atual - nascimento

if idade < 18:
	print(f'Você ainda tem {idade} ainda não precisa se alistar, você ainda tem {18 - idade} anos')
elif idade == 18:
	print(f'Dado sua idade de {idade}, esta na hora do alistamento')
else:
	print(f'Você ja tem {idade}, você ja deveria ter se alistado a {idade - 18}')

# posso usar 
#from datetime import date
#atual = date.today().year
