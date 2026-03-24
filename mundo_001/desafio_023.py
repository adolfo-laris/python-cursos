##Desafio 023: Faça um programa que leia um número de 0 a 9999 e mostre na tela cada um dos digitos separados.
#Ex: Digite um numero: 1834. Unidade = 4, dezena = 3, centena = 8, milhar = 1

a = 'Desafio 023'
print('{:=^50}'.format(a))

x = input('Digite um numero inteiro com quatro casas:  ')
u = x // 1 % 10
d = x // 10 % 10
c = x // 100 % 10
m = x // 1000 % 10

print(f'A unidade é {u}, a dezena é {d}, a centena é {c} e o milhar é {m}')


