#Conversor de temperatura: Escreva um programa que converta uma temperatura digitada em °C e converta para °F
a = 'Desafio 014'
print('{:=^50}'.format(a))

c = float(input('Qual a temperatura em graus celcius? C°'))
print(f'A temperatura em Farenheit é {((9*c)/5) + 32} °F')
