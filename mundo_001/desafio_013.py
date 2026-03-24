## Faça um algoritmo que leia o salário de um funcionario e mostre seu novo salário com 15% de aumento
a = 'Desafio 013'
print('{:=^50}'.format(a))

salario = float(input('Qual o valor do salario?	'))
print(f'Dado que o salario originalmente é {salario:.2f} reais, com 15% de aumento será {salario + ((salario*15)/100)} reais')

