#Desafio 066: Crie um programa que leia VARIOS NÚMEROS inteiros pelo teclado. O programa só vai parar quando o usuário digitar 999, que é a CONDIÇÃO DE PARADA. No final, mostre quantos números foram digitados e qual foi a soma entre eles (desconsiderando o flag).
a = 'DESAFIO 066'
print(f'{a:=^30}')
n = cont = soma = 0
while n != 999:
	n = int(input('Insira um número inteiro(flag == 999):	'))
	if n == 999:
		break
	cont += 1
	soma += n
print(f'Dado {cont} números inseridos, a soma total é {soma}')

