##Desafio 029: Escreva um programa que leia a velocidade de um carro. Se ele ultrapassar 80 km/h, mostre uma mensagem dizendo que ele foi multado. A multa vai custar R$7,00 por km acima do limite.

a = 'Desafio 029'
print('{:=^50}'.format(a))

v = int(input('Digite a velocidade que está em km:	'))
if v > 80:
	print(f'Como você esta acima da velocidade de 80 km, sua multa será R$ {(v - 80)*7} reais')
else:
	print('Dentro da velocidade permitida')

