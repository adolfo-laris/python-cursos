#Desafio 059: Crie um programa que leia DOIS VALORES mostrando um MENU na tela: 
#[1] somar
#[2] multiplicar
#[3] maior
#[4] novos números
#[5] sair do programa
#Seu programa deverá realizar a operação solicitada em cada caso.
n = 0
a = 'Desafio 059'
print('{:=^}'.format(a))

x = float(input('Digite o primeiro número:	'))
y = float(input('Digite o seguundo número:	'))

while n != 5:
	n = int(input('''Qual função que deseja?
	[1] Soma
	[2] Multiplicação
	[3] Maior
	[4] Novos Numeros
	[5] Sair do Programa
					'''))
	if n == 1:
		soma = x + y
		print(f'A soma é {soma}')
	elif n == 2:
		mult = x * y
		print(f'A multiplicação é {mult}')
	elif n == 3:
		if x > y:
			maior = x
		else:
			maior = y
		if x == y:
			print(f'{x} é igual a {y}')
		print(f'entre {x} e {y} o maior é {maior}')
		
	elif n == 4:
		x = float(input('Digite o primeiro número:	'))
		y = float(input('Digite o seguundo número:	'))	
	elif n == 5:
		print('Bye.. Bye..')
	else:
		print('ERROR! Escolha novamente..')
