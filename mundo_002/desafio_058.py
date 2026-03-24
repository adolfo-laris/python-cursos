#Desafio 058: Melhore o jodo do Desafio 028 onde o computador vai 'pensar' em um NÚMERO ENTRE 0 E 10. Só que agora o jogador vai tentar adivinhar até acertar, mostrando no final quantos palpites foram necessarios para vencer.

a = 'Desafio 058'
print('{:=^20}'.format(a))
from time import sleep
import random
print('-=-'* 20)
print('Adivinha o numero que estou pensando.. (entre 0 e 10)')
print('-=-'* 20)
n = 100
x = random.randint(1,10)
print('PROCESSANDO..')
sleep(3)
y = 1
while n != x:
	n = int(input('Que número você acha que é?	'))
	sleep(1)
	if x == n:
		print('Você acertou!')
	else:
		print('Errou! Esta sem sorte.. tente novamente!')
		y += 1
print(f'Dado que você escolheu o número {n} e o random deu {x}, você acertou na {y}° tentativa')
