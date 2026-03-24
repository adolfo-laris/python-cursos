#Desafio 070: Crie um programa que leia o nome e o preço de vários produtos. O programa deverá perguntar se o usuário vai continuar. No fim, mostre:
## a. Qual é o total gasto na compra.
## b. Quantos produtos custam MAIS de R$1000.
## c. Qual é o nome do produto mais barato.

a = 'Desafio 070'
print(f'{a:=^30}')
nome = nomeP = ' '
preço = cont = gastoT = preçoM = menorP = 0 
while True:
	nome = str(input('Nome do Produto:	')).upper()
	preço = float(input('Preço do produto: R$	'))
	cont += 1
	gastoT += preço
	if preço >= 1000:
		preçoM += 1
	if cont == 1 or preço < menorP:
		menorP = preço
		nomeP = nome
	b = ' '
	while b not in 'SN':
		b = str(input('Quer continuar? [S/N]	')).upper()[0]
	if b == 'N':
		break
print('{:-^30}'.format('FIM DO CADASTRAMENTO'))
print(f''' Dado os {cont} produtos cadastrados, temos:
- O gasto total é R${gastoT} reais;
- Houve {preçoM} produtos acima de mil reais;
- O produto {nomeP} é o mais barato com R${menorP} reais. ''')
