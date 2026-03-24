#desafio_72
'''
Crie um programa que tenha uma tupla totalmente preenchida com uma contagem por extenso, de zero ate vinte.
Seu programa devera ler um numero pelo teclado (entre 0 e 20) e mostra-lo por extenso.
'''

numero_extenso = ('zero', 'um', 'dois', 'tres', 'quatro',
    'cinco', 'seis', 'sete', 'oito', 'nove',
    'dez', 'onze', 'doze', 'treze', 'catorze',
    'quinze', 'dezesseis', 'dezessete', 'dezoito', 'dezenove',
    'vinte')

while True:
    n = int(input('Digite um numero entre 0 e 20: '))
    if (n >=0) and (n<=20):
        print(f'Voce digitou o numero: {numero_extenso[n]}')
        break
    else:
        print('\033[0;31mERRO! Digite um numero inteiro valido entre 0 e 20.\033[m')
