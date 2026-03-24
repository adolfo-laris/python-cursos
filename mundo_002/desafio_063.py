#Desafio 063: Escreva um programa que leia um número n inteiro e mostre na tela os n primeiros elementos de uma SEQUENCIA DE FIBONACCI.

a = 'Desafio 063'
print('{:=^}'.format(a))
print('Sequencia de FIBONACCI')

n = int(input('Quantos termos quer?	'))
i = 1
x = 1
y = 0
print(f'{y}', end=' -> ')
while i <= n:
	i +=1
	print(f'{x}', end=' -> ')
	x = x + y
	y = x - y
print('FIM')



