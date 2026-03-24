##Desafio 026: Faça um programa que leia uma frase pelo teclado e mostre:
#a. Quantas vezes aparece a letra "A"
#b. Em que posição ela aparece a primeira vez.
#c. Em que posição ela aparece a última vez.

a = 'Desafio 026'
print('{:=^50}'.format(a))

frase = str(input('Digite uma frase qualquer:   ')).strip()
frase = frase.lower()
#a.
y = frase.count('a')
print(y)
#b.
y = frase.find('a') + 1
print(y)

#c.
y = frase.rfind('a') + 1
print(y)

