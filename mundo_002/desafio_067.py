#Desafio 067: Faça um programa que mostre a tabuada de varios números, um de cada vez, para cada valor digitado pelo usuario. O programa será interrompido quando o número for nevativo.
a = 'DESAFIO 067'
print(f'{a:=^30}')
print('TABUADA')
while True:
	i = int(input('Insira um número inteiro(flag número negativo):	'))
	if i < 0:
		break
	for c in range(0,11):
		print(f'{c} X {i} = {c * i}')
print('Fim!')
	
		





