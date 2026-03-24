# Desafio 071: Crie um programa que simule o funcionamento de um CAIXA ELETRONICO. No inicio, pergunte ao usuário qual o VALOR A SER SACADO (número inteiro) e o programa vai informar quantas céduças de cada valor serão entregues.
##OBS. Considere que o caixa possui cédulas de R$50, R$20, R$10 e R$1.
print("{:-^40}".format(" DESAFIO 071 "))
saque = totced = 0
print("-" * 30)
print(
    """Cédulas disponiveis:
- R$50 reais
- R$20 reais
- R$10 reais
- R$ 1 real.	"""
)
print("-" * 30)
saque = int(input("Qual valor a ser sacado? R$	"))
tot = saque
ced = 50
while True:
    if tot >= ced:
        tot -= ced
        totced += 1
    else:
        if totced > 0:
            print(f"Total de {totced} cédulas de R${ced}")
        if ced == 50:
            ced = 20
        elif ced == 20:
            ced = 10
        elif ced == 10:
            ced = 1
        totced = 0
        if tot == 0:
            break
