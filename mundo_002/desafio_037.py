#Desafio 037: Escreva um programa que leia um número inteiro qualquer e peça para o usuário escolher qual será a base de conversão: - 1 para binário, 2 para octal, 3 para hexadecimal

a = 'DESAFIO 030'
print('{:=^50}'.format(a))
n = int(input('Digite um número inteiro:	'))
x = int(input(''' Escolha umadas bases para conversão:
		[1] converter para BINÁRIO
		[2] converter para OCTAL
		[3] converter para HEXADECIMAL
		Sua opção:	'''))
if x == 1:
	print(f'{n} convertido para BINÁRIO é igual á {bin(n)[2:]}')
elif x == 2:
	print(f'{n} convertido para OCTAL é igual á {oct(n)[2:]}')
elif x == 3:
	print(f'{n} convertido para HEXADECIMAL é igual á {hex(n)[2:]}')
else:
	print('ERROR! NUMERO INCORRETO, ESCOLHA UM DOS TRÊS NÚMEROS ACIMA!')


