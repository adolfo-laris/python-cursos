##Desafio 027: Faça um programa que leia o nome completo de uma pessoa, mostre em seguida  primeiro e o ultimo nome separadamente
#ex: Ana maria de Souza. Primeiro: Ana, ultimo = Souza.

a = 'Desafio 027'
print('{:=^50}'.format(a))

frase = str(input('Digite seu nome:   ')).strip()
x = frase.split()
print(x)
y = x[len(x)-1]
print(f'Seu primeiro nome é: {x[0]} e seu ultimo nome é: {y}')




