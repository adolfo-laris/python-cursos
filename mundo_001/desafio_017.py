#Desafio 17: Faça um programa que leia o comprimento do cateto oposto e do cateto adjacente de um triangulo retangulo, calcule e mostre o comprimento da hipotenusa.

from math import hypot
a = 'Desafio 017'
print('{:=^50}'.format(a))

co = float(input('Cateto oposto: '))
ca = float(input('Cateto adjacente: '))
print(f'Dado que o CO é {co} e CA é {ca}, a hipotenusa é {hypot(co, ca):.2f}')
