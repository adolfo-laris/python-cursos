#Desafio 040: Crie um programa que leia duas notas de um aluno e calcule sua média, mostrando uma mensagem no final, de acordo com a média atingida: - Média abaixo de 5.0: REPROVADO; - Média entre 5.0 e 6.9: RECUPERAÇÃO; - Média 7.0 ou superior: APROVADO

a = 'DESAFIO 030'
print('{:=^50}'.format(a))

print('-=-' * 20)
print('MÉDIA')
print('-=-' * 20)

n1 = float(input('1° nota:	'))
n2 = float(input('2° nota:	'))

m = (n1 + n2) / 2

if m >= 7:
	print(f'Dado a média {m}, aluno APROVADO!')
elif m < 7 and m >= 5:
	print(f'Dado a média {m}, aluno de RECUPERAÇÃO!')
else:
	print(f'Dado a média {m}, o aluno foi REPROVADO!')
