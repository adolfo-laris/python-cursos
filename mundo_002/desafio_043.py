#Desafio 043: Desenvolva uma lógica que leia o peso e a altura de uma pessoa, calcule seu IMC e mostre seu status, de acordo com a tabela abaixo: - Abaixo de 18.5: Abaixo do Peso; - Entre 18.5 e 25: Peso Ideal; - 30 até 40: Obesidade; - Acima de 40: Obesidade morbida.

a = 'DESAFIO 043'
print('{:=^50}'.format(a))

peso = float(input('Informe seu peso (em kg):	'))
altura = float(input('Informe sua altura (em m):	'))

IMC = peso / (altura**2)

if IMC < 18.5:
	print(f'Seu IMC é {IMC:.2f}, ABAIXO DO PESO!')
elif IMC >= 18.5 and IMC <= 25: # 18.5 <= imc <= 25
	print(f'Seu IMC é {IMC:.2f}, PESO IDEAL!')
elif IMC > 25 and IMC < 30:
	print(f'Seu IMC é {IMC:.2f}, SOBREPESO')
elif IMC >= 30 and IMC < 40:
	print(f'Seu IMC é {IMC:.2f}, OBESIDADE!')
else: 
	print(f'Seu IMC é {IMC:.2f}, OBESIDADE MORBIDA!')

