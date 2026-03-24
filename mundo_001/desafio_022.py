##Desafio 022: Crie um programa que leia o nome completo de uma pessoa e mostre:
#a. O nome com todas as letras maiusculas
#b. O nome com todas as letras minusculas
#c. Quantas letras ao todo (sem espaço)
#d. Quantas letras tem o primeiro nome

a = 'Desafio 022'
print('{:=^50}'.format(a))

x = str(input("Digite uma frase:  "))

#a.
print(f'{x.upper()}')
#b.
print(f'{x.lower()}')
#c.
y = x.split()
n = ''.join(y)
print(f'{len(n)}')
#len(x) - x.count(' ') outra forma de fazer 
#d.
print(f'{len(y[0])}')

