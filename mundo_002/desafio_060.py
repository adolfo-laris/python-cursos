#Desafio 060: Faça um programa que leia um número qualquer e mostre o seu fatorial.

a = 'Desafio 060'
print('{:=^}'.format(a))

x = int(input('Digite um número inteiro para saber seu fatorial:	'))
fat = 1
n = 1
c = n
while n <= x:
	fat *= n
	n += 1
print(f'O fatorial de {x} é {fat}')


