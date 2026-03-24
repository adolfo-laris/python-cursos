## interrompendo repetições com o while ##
## em python a gente não declara variavel, a gente inicializa ###
# while True:
# 	if ():
#		passo
#	if ():
#		pula
#	if ():
#		pega
#	if ():
#		pula
#		break ### INTERROMPE A EXECUSSÃO ###
# pega

#exemplo:
n = s = 0
while True:
	n = int(input('Digite um número:	'))
	if n == 999:
		break
	s += n
print(f'A soma vale {s}')

##DESAFIOS
#Desafio 066: Crie um programa que leia VARIOS NÚMEROS inteiros pelo teclado. O programa só vai parar quando o usuário digitar 999, que é a CONDIÇÃO DE PARADA. No final, mostre quantos números foram digitados e qual foi a soma entre eles (desconsiderando o flag).

#Desafio 067: Faça um programa que mostre a tabuada de varios números, um de cada vez, para cada valor digitado pelo usuario. O programa será interrompido quando o número for nevativo.

#Desafio 068: Faça um programa que jogue PAR OU IMPAR com o computador. O jogo só será interrompido quando o jogador PERDER, mostrando o total de vitórias consecutivas que ele conquistou no final do jogo.

#Desafio 069: Crie um programa que leia a IDADE de várias pessoas. A cada pessoa cadastrada, o programa devera perguntar se o ÚSUARIO quer ou não continuar. No final, mostre:
## a. quantas pessoas tem mais de 18 anos.
## b. quantos homens foram cadastrados.
## c. quantas mulheres tem mais de 20 anos.

#Desafio 070: Crie um programa que leia o nome e o preço de vários produtos. O programa deverá perguntar se o usuário vai continuar. No fim, mostre:
## a. Qual é o total gasto na compra.
## b. Quantos produtos custam MAIS de R$1000.
## c. Qual é o nome do produto mais barato.

#Desafio 071: Crie um programa que simule o funcionamento de um CAIXA ELETRONICO. No inicio, pergunte ao usuário qual o VALOR A SER SACADO (número inteiro) e o programa vai informar quantas céçuças de cada valor serão entregues. 
##OBS. Considere que o caixa possui cédulas de R$50, R$20, R$10 e R$1.
