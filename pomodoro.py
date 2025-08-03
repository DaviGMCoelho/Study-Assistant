import time
import os
import pygame

pygame.init()
pygame.mixer.music.load('somAlarme.mp3')

TAMANHO_ESPACO = 40

ciclos_disponiveis = []

ciclo = {
    'tempo_estudo': 0,
    'pausa_curta': 0,
    'pausa_longa': 0,
    'sessoes': 0,
    'pausas': 4
}


def apagarTela(tempo):
	if os.name == 'nt':  # Para Windows
		time.sleep(tempo)
		os.system('cls')
	else:  # Para Mac e Linux
		time.sleep()
		os.system('clear')


def criarTitulo(mensagem):
	mensagem = mensagem.center(TAMANHO_ESPACO)
	print('='*TAMANHO_ESPACO)                  
	print(f'{mensagem:}')
	print('='*TAMANHO_ESPACO)	


def pegaInformacoes():
    criarTitulo('Digite o tempo em minutos!')
    while True:
        try:  
            tempo_estudo = int(input('Digite o tempo das sessões: ')) * 60
            ciclo['tempo_estudo'] = tempo_estudo
            break
        except:
            criarTitulo('Digite apenas números inteiros')
            apagarTela(2)
            continue
    apagarTela(2)

    while True:
        try:
            pausa_curta = int(input('Digite o intervalo entre as sessões: ')) * 60
            ciclo['pausa_curta'] = pausa_curta
            break
        except:
            criarTitulo('Digite apenas números inteiros')
            apagarTela(2)
            continue
    apagarTela(2)

    while True:
        try:
            pausa_longa = int(input('Digite o tempo da pausa longa: ')) * 60
            ciclo['pausa_longa'] = pausa_longa
            break
        except:
            criarTitulo('Digite apenas números inteiros')
            apagarTela(2)
            continue
    apagarTela(2)

    while True:
        try:
            sessoes = int(input('Digite quantas sessões quer fazer: '))
            ciclo['sessoes'] = sessoes
            break
        except:
            criarTitulo('Digite apenas números inteiros')
            apagarTela(2)
            continue

    criarTitulo('Informações necessárias foram coletadas!')
    apagarTela(3)


def executaCiclo():
    criarTitulo('Iniciando ciclo')
    apagarTela(3)

    for sessao in range(ciclo['sessoes']):
        criarTitulo('Em tempo de estudo')
        time.sleep(ciclo['tempo_estudo'])
        pygame.mixer.music.play()
        apagarTela(0)

        if (sessao + 1) % 4 == 0:
            criarTitulo('Em pausa longa')
            time.sleep(ciclo['pausa_longa'])
            pygame.mixer.music.play()
            apagarTela(0)
        else:
            criarTitulo('Em pausa curta')
            time.sleep(ciclo['pausa_curta'])
            pygame.mixer.music.play()
            apagarTela(0)

        
if pegaInformacoes() != False:
     executaCiclo()
    