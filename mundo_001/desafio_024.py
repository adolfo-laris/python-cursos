##Desafio 024: Crie um programa que leia o nome de uma cidade e digite se ela começa ou não com o nome "SANTO".

a = 'Desafio 024'
print('{:=^50}'.format(a))

x = str(input('Nome da cidade:   ')).strip()
print(f'{(x[:5].upper() == 'SANTO'}')
