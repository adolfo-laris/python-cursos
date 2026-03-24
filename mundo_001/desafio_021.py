#Desafio 21: Faça um programa em python que abra e reproduza o áudio de arquivo MP3.

import pygame

a = 'Desafio 021'
print('{:=^50}'.format(a))

pygame.init()
pygame.mixer.music.load('SMB.mp3')
pygame.mixer.music.play()
input('Curte o som')
