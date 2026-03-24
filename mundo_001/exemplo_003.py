# strings são funções, dentro elas temos:

# int: para números inteiros
# float: para números flutuantes (com virgula) ou real
# bool: valores lógicos ou boleanos (True or False)
# str: strings (textos), sempre entre aspas

# ex_01: print('A soma vale', s)
# ex_02: priint(f'A soma vale {s}')

n1 = float(input('Digite um valor: '))
print(type(n1))
n2 = float(input('Digite outro valor: '))
print(type(n2))
print(f'A soma de {n1} + {n2} é {n1+n2}')

n = input('Digite algo:  ')
print(n.isnumeric())
