#desafio_75
'''
Desenvolva um programa que leia quatro valores pelo teclado e guarde-os em uma tupla. No final mostre:
A. Quantas vezes aparece o valor 9.
B. Em que posicao foi digitado o primeiro valor 3.
C. Quais foram os numeros pares.
'''
print('Adicione quatro numeros:')

n = (input('Digite o 1o numero: '), 
     input('Digite o 2o numero: '), 
     input('Digite o 3o numero: '), 
     input('Digite o 4o numero: '))

print(f'Os numeros digitados foram: {n}')

print(f'A. Voce digitou o numero 9 {n.count(9)} vezes')

if '3' in n:
    pos = n.index('3')
    print(f'B. O tres esta na posicao {pos+1}')
else:
    print('B. Numero tres nao foi digitado.')

par =[]
for i in range(len(n)):
    if int(n[i]) % 2 == 0:
        par.append(n[i])
print(f'C. Os numeros pares sao: {par}')
