#Desafio 044: Elabore um programa que calcule o valor a ser pago por um produto, considerando o seu *preço normal* e *condição de pagamento*: - Á vista dinheiro/cheque: 10% de desconto; À vista no *cartão*: 5% de desconto; - Em até 2x no cartão, preço normal; - 3x ou mais no cartão: 20% de juros.

a = 'DESAFIO 044'
print('{:=^50}'.format(a))
print('-=-' * 20)
print('VALOR PAGO PELO PRODUTO')
print('-=-' * 20)

preço = float(input('Informe o preço do produto:	'))
x = int(input('''INDIQUE A FORMA DE PAGAMENTO:
		1 - Á vista dinheiro/cheque:	
		2 - À vista no cartão:	
		3 - Em até 2x no cartão:
		4 - 3x ou mais no cartão:	
							'''))
if x == 1:
	print(f'A vista no dinheiro/cheque, você tem 10% de desconto, o valor é {preço - (preço * 0.1)}')
elif x == 2:
	print(f'À vista no cartão, você tem 5% de desconto, o valor é {preço - (preço * 0.05)}')
elif x == 3:
	print(f'Em até 2x no cartão, modalidade sem desconto, preço é {preço}')
elif x == 4: 
	print(f'3x ou mais no cartão, acrescimo de 20% no valor, o preço é {preço + (preço * 0.2)}')
else:
	print('ERRO! PRECIONE UM DOS NÚMEROS INDICADOS ACIMA!')
