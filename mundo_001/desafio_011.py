## Faça um programa que leia a largura e a altura de uma parede em metros, calcule a sua área e a quantidade de tinta necessaria para pinta-la, sabendo que cada litro de tinta pinta uma área de 2m²
a = 'Desafio 11'
print('{:=^50}'.format(a))

largura = float(input('Digite a largura da parede em metros:   '))
altura = float(input('Digite a altura da parede em metros:   '))

print(f'Dado que a largura é {largura} m e a altura é {altura}, teremos {largura*altura} m².')
print(f'Então, para {largura*altura} m² dado, precisaremos de {((largura*altura)/2):.2f} litros de tinta')


