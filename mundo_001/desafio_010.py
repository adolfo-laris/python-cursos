## Crie um programa que leia quanto você tem na carteira e mostre quantos Dólares ela pode comprar. Considere que US$1,00 == R$3,27
a = 'Desafio 010'
print('{:=^40}'.format(a))

n = float(input('Quanto tem na carteira? R$  '))
print(f'Dado que você tem {n} reais na carteira, em dolar você teria {(n/3.27):.2f} dolares.')


