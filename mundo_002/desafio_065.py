#Desafio 065: Crie um programa que leia varios números inteiros pelo teclado. No final da execução, mostre a média de todos os valores e o maior e o menor valor lido. O programa deve perguntar ao usuario se ele quer ou não continuar a digitar valores.

a = 'Desafio 065'
print('{:=^30}'.format(a))

n = int(input('Quantos números deseja inserir?		'))
soma = maior = menor = 0
c = 1
while c <= n:
	x = float(input('Digite um número:	'))
	if c == 1:
		maior = x
		menor = x
	else:
		if x > maior:
			maior = x
		if x < menor:
			menor = x
	c += 1
	soma = soma + c
soma = (soma/c)
print(f'Foram inseridos {n} números, a média dele é {soma:.2f}, e o maior é {maior} e o menor é {menor}')
print('FIM')
