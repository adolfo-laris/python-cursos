## Faça um programa que leia algo pelo teclado e mostre na tela o seu tipo primitivo e todas as informações sobre ele

n = input('Digite algo:  ')
print(type(n))
print(f'Só tem espaços? {n.isspace()}')
print(f'É um número? {n.isnumeric()}')
print(f'É alfabético? {n.isalpha()}')
print(f'É alfanumerico? {n.isalnum()}')
print(f'Está em maiusculo? {n.isupper()}')
print(f'Esta em minusculo? {n.islower()}')
print(f'Esta capitalizado? {n.istitle()}')




