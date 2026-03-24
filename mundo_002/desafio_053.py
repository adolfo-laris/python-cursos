#Desafio 053: Crie um programa que leia uma FRASE qualquer e diga se ela é um palindromo, desconsiderando os espaços.

a = 'DESAFIO 053'
print('{:=^20}'.format(a))

frase = str(input('Escreva uma frase:	')).rstrip().lstrip().upper()
#n = len(frase)
#print(n)
print(f'[frase]')
print(f'{frase[::-1]}')

if frase == frase[::-1]:
	print(f'A string {frase} é um palindromo!')
else:
	print(f'A string {frase} não é um palindromo!')
