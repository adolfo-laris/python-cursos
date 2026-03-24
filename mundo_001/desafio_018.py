#Desafio 18: faça um programa que leia um angulo qualquer e mostre na tela o valor do seno, cosseno e a tangente.

from math import sin, cos, tan, radians
a = 'Desafio 018'
print('{:=^50}'.format(a))

angulo = float(input('Digite um angulo: '))

print(f'Dado o angulo {angulo}, seu seno é {sin(radians(angulo)):2f}, seu cosseno é {cos(radians(angulo)):2f} e a tangente é {tan(radians(angulo)):2f}')
