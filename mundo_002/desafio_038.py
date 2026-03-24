#Desafio 038: Escreva um programa que leia dois números inteiros e compare-os, mostrando na tela uma mensagem: - O o primeiro valor é maior; - O segundo valor é maior; -Não existe valor maior, os dois são iguais.

a = 'DESAFIO 038'
print('{:=^50}'.format(a))

print('-=-' * 30)
print('Comparador numerico')
print('-=-' * 30)

x = int(input('Digite o primeiro numero:	'))
y = int(input('Digite o segundo numero:		'))

if x > y:
	print(f'O Maior número é {x} e o Menor número é {y}')
if y > x:
	print(f'O Maior número é {y} e o Menor número é {x}')
if x == y:
	print(f'Os números são iguais {x}')

