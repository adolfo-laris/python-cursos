#Desafio 036: Escreva um programa para aprovar o emprestimo bancário para a compra de uma casa. O programa vai perguntar o *valor da casa*, o *salario* do comprador e em *quantos anos* vai pagar. Calcule o valor da prestação mesal sabendo que ele não pode exceder 30% do salario ou então o emprestimo será negado.

a = 'DESAFIO 036'
print('{:=^50}'.format(a))

print('-=-' * 30)
print('EMPRESTIMO BANCARIO')
print('-=-' * 30)

casa = float(input('Informe o valor da casa:	'))
salario = float(input('Informe o seu salario:	'))
anos = float(input('Informe em quantos anos deseja quitar o emprestimo:	'))

prestacao = casa / (anos * 12)

if prestacao > 0.3 * salario:
	print('EMPRESTIMO NÃO APROVADO - excede o limite de 30% do salario mensal')
	print(f'A mensalidade ficaria em R$ {prestacao:.2f} reais mensais')
else:
	print('EMPRESTIMO APROVADO - dentro do limite permitido pelo banco')
	print(f'A mensalidade será de R$ {prestacao:.2f} reais por mês')
