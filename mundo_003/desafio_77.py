#desafio_77
'''
Crie um programa que tenha uma tupla com varias palavras (nao usar acento).
Depois disso, voce deve mostrar, para cada palavra, quais sao as suas vogais.
'''

lista_nomes = (
    "Ana", "Bruno", 
    "Carlos", "Daniela", 
    "Eduardo", "Fernanda", 
    "Gabriel", "Helena", 
    "Igor", "Juliana"
    )

for nome in lista_nomes:    
    print(f'\nNo nome: {nome} tem:', end=' ')
    for l in nome:
        if l.lower() in 'aeiou':
            print(l, end=' ')

