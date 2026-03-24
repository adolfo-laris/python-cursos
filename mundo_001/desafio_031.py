#Desafio 031: Desenvolva um programa que pergunte a distancia de uma viagem em KM. Calcule o preço da passagem, cobrando R$0.5 por km para viagens até 200 km e R$0,45 para viagens mais longas.

a = 'DESAFIO 031'
print('{:=^50}'.format(a))

dis = int(input('Qual a distância da viagem em km:	'))
if dis <= 200:
	print(f'O valor da viagem é R${dis*0.5} reais')
else:
	print(f'O valor da viagem é R${dis*0.45} reais')
