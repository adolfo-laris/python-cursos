#desafio_73
'''
Crie uma tupla preenchida com os 20 primeiros colocados da Tabela do Campeonaro Brasileiro de Futebol,
na ordem de colocacao. Depois mostre:
A. Apenas os 5 primeiros colocados.
B. Os ultimos 4 colocados da tabela.
C. Uma lista com os times em ordem alfabetica.
D. Em que posicao na tabela esta o time CHapecoense.
'''

#25/03/2026
times = (
"São Paulo",
"Palmeiras",
"Flamengo",
"Fluminense",
"Bahia",
"Red Bull Bragantino",
"Coritiba",
"Athletico-PR",
"Grêmio",
"Corinthians",
"Vitória",
"Mirassol",
"Atlético-MG",
"Santos",
"Vasco da Gama",
"Internacional",
"Botafogo",
"Chapecoense",
"Remo",
"Cruzeiro"
)
print('-='*20)
print(f'A. Os cinco primeiros colocados sao: {times[0:5]}')
print('-='*20)
print(f'B. Os quatro ultimos colocados sao: {times[16:]}') #times[-4:]
print('-='*20)
print(f'C. A lista de times em ordem alfabetica e: {sorted(times)}')
print('-='*20)
if 'Chapecoense' in times:
    pos = times.index('Chapecoense')
    print(f'A posicao do Chapecoense e: {pos+1}')
else:
    print('O chapecoense nao esta entre os 20 primeiros da tabela do brasileirao!')