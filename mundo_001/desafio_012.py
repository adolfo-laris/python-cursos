## Faça um algortimo que leia o preço de um produto e mostre seu novo preço com 5% de desconto
a = 'Desafio 012'
print('{:=^50}'.format(a))

preço = float(input('Qual o preço do produto? R$	'))
print(f'Dado que o preço do produto originalmente é {preço:.2f} reais, com 5% de desconto será {preço -((preço*5)/100)} reais')

