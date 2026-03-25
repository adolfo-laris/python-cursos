#desafio_76
'''
Crie um program que tenha uma tupla unica com nomes de produtos e seus respectivos precos, na sequencia.
No final, mostre uma listagem de precos, organizando os dados em forma tabular.
'''

lista_produtos = (
    "Arroz 5kg", 25.90,
    "Feijão Carioca 1kg", 8.50,
    "Óleo de Soja 900ml", 6.20,
    "Açúcar Refinado 1kg", 4.10,
    "Café Torrado 500g", 15.99,
    "Macarrão Espaguete 500g", 3.80,
    "Leite Integral 1L", 5.50,
    "Pão de Forma", 7.20,
    "Sabão em Pó 1kg", 12.00,
    "Detergente Líquido", 2.15
)
print('-='*20)
print(f'{"LISTAGEM DE PRECOS":^40}')
print('-='*20)
i=0
while i<len(lista_produtos):
    print(f'{lista_produtos[i]:.<30}  R$ {lista_produtos[i+1]:>5.2f}')
    i+=2
print('-='*20)