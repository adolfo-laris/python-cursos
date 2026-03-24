#Aluguel de carro: Escreva um programa que pergunte a quantidade de km percorrido por um carro alugado e a quantidade de dias pelos quais ele foi alugado. Calcule o preço a pagar, sabendo que o carro custa R$60 por dia e R$0,15 por km rodado.
a = 'Desafio 015'
print('{:=^50}'.format(a))

d = float(input('Quantos dias de aluguel? '))
km = float(input('quantos km rodados?  '))
print(f'Dado que o usuario alugou por {d} dias e rodou {km} km, o custo é R${(60*d)+(0.15*km)} reais')

