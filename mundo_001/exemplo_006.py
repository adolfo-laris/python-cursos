##Manipulação de string - manipulação de cadeia de caracteres
# frase = 'Curso em Video Python' ,sempre inicia em zero a contagem

#tecnica de Fatiamento
# - frase[9], lê somente o caracter 9
# - frase[9:13], vai ler do 9 ao 12, o ultimo valor não entra na contagem
# - frase[9:21:2], vai começar no caracter 9, terminar no 20, pulando de 2 em 2
# - frase[:5], vai começar do 0 até o caracter quatro
# - frase[15:], vai iniciar no caracter 15 e ir até o final
# - frase[9::3], vai começar do 9 ir até o fim, lendo de 3 em 3 caracteres

#tecnica de Análise
# - len(frase), lê o comprimento da frase
# - frase.count('o'), conta quantas letras 'o' tem na string *frase*
# - frase.count('o',0,13), vai ler do caracter 0 ao 12 quantas letras 'o' tem
# - frase.find('deo'), procura a os caracteres 'deo' na string frase e onde encontrou
# - frase.find('Android'), vai procurar dentro da string, se não existir dentro, ele retorna o valor -1
# - 'Curso' in frase, existe a palavra curso na string *frase*? resposta é true or false

#Tecnica de Transformação
# - frase.replace('Python','Android'), trocaria a palavra python por android
# - frase.upper(), vai deixar tudo em maiusculo
# - frase.lower(), vai deixar tudo em minusculo
# - frase.captalize(), pega uma string inteira, deixa minimizado e só a primeira letra deixa em maiusculo
# - frase.title(), le e entende qual palavra é qual, via espaço, e deixa cada letra inicial em maiusculo
# - frase.strip(), lê e remove espaços inuteis no fim e inicio da string, os intermediarios ele mantem
# - frase.rstrip(), remove apenas os espaços inuteis do lado direito (right)
# - frase.lstrip(), remove apenas os espaços inuteis do lado esquerdo (left)

#Tecnica de Divisão
# - frase.split(), ocorre uma divisão nas strings considerando os espaços

#Tecnica de Junção
# - '-'.join(frase), vai juntas as strings separadas por tracinho, se quiser espaço só colocar ' '

# Quando quero escrever uma mds longa e separada em linhas, só colocar print(""" frase separa por linha """)

#Desafios
##Desafio 022: Crie um programa que leia o nome completo de uma pessoa e mostre:
#a. O nome com todas as letras maiusculas
#b. O nome com todas as letras minusculas
#c. Quantas letras ao todo (sem espaço)
#d. Quantas letras tem o primeiro nome

##Desafio 023: Faça um programa que leia um número de 0 a 9999 e mostre na tela cada um dos digitos separados.
#Ex: Digite um numero: 1834. Unidade = 4, dezena = 3, centena = 8, milhar = 1

##Desafio 024: Crie um programa que leia o nome de uma cidade e digite se ela começa ou não com o nome "SANTO".

##Desafio 025: Crie um programa que leia o nome de uma pessoa e diga se ela tem "SILVA" no nome.

##Desafio 026: Faça um programa que çeia uma frase pelo teclado e mostre:
#a. Quantas vezes aparece a letra "A"
#b. Em que posição ela aparece a primeira vez.
#c. Em que posição ela aparece a última vez.

##Desafio 027: Faça um programa que leia o nome completo de uma pessoa, mostre em seguida  primeiro e o ultimo nome separadamente
#ex: Ana maria de Souza. Primeiro: Ana, ultimo = Souza.

