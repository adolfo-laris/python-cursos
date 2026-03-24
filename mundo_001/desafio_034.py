##Desafio 034: Escreva um programa que leia o salario de um funcionario e calcule o valor do seu aumento. Para salarios superiores a R$1250.00, calcule um aumento de 10%. Para os inferiores ou iguais, o aumento é de 15%.

a = 'DESAFIO 034'
print('{:=^50}'.format(a))

salario = float(input('Informe seu salario:	'))
if salario >= 1250:
	s = salario + (salario*0.1)
else:
	s = salario + (salario*0.15)
print(f'Dado que seu salario inicial é R${salario} reais, com o aumento R${s} reais')

