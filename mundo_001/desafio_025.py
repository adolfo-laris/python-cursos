##Desafio 025: Crie um programa que leia o nome de uma pessoa e diga se ela tem "SILVA" no nome.

a = 'Desafio 025'
print('{:=^50}'.format(a))

x = str(input('Digite seu nome:   ')).strip()
y = 'SILVA' in x.upper()
print(y)


