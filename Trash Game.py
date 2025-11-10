import pygame
import time
import sys
from pygame import mixer
import random
import math
import sqlite3

def criar_banco():
    conexao = sqlite3.connect("ranking.db")
    cursor = conexao.cursor()
    cursor.execute("""create table if not exists jogadores(
        id integer primary key autoincrement,
        nome text unique,
        pontuacao integer default 0
    );""" 
    )
    conexao.commit()
    conexao.close()

def registrar_jogador(nome):
    conexao = sqlite3.connect("ranking.db")
    cursor = conexao.cursor()
    cursor.execute("INSERT OR IGNORE INTO jogadores (nome,pontuacao) VALUES(?,0)",(nome,))
    conexao.commit()
    conexao.close()

def atualizar_pontuacao(nome,pontuacao):
    conexao = sqlite3.connect("ranking.db")
    cursor = conexao.cursor()
    cursor.execute("UPDATE jogadores set pontuacao = MAX(pontuacao,?) where nome = ?",(pontuacao,nome))
    conexao.commit()
    conexao.close()

def obter_ranking():
    conexao = sqlite3.connect("ranking.db")
    cursor = conexao.cursor()
    cursor.execute("SELECT nome,pontuacao FROM jogadores order by pontuacao desc")
    ranking = cursor.fetchall()
    conexao.commit()
    conexao.close()
    return ranking


#Initialize pygame
pygame.init()

#Display Size
screen = pygame.display.set_mode((1000, 700))

def obter_nome_jogador():
    nome = ""
    font = pygame.font.Font('cute text.ttf', 40)
    ativo = True

    while ativo:
        screen.fill((255, 255, 255))
        texto = font.render("Digite seu nome e pressione ENTER:", True, (6, 57, 112))
        screen.blit(texto, (100, 200))
        nome_texto = font.render(nome, True, (6, 57, 112))
        screen.blit(nome_texto, (100, 300))
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    if nome.strip() != "":
                        ativo = False
                elif event.key == pygame.K_BACKSPACE:
                    nome = nome[:-1]
                else:
                    if len(nome) < 12:
                        nome += event.unicode
    return nome

criar_banco()
nome_jogador = obter_nome_jogador()
registrar_jogador(nome_jogador)

#Background
background = pygame.image.load('background.png')
IN_background = pygame.image.load('instruction.png')
PG_background = pygame.image.load('pregame_screen.png')
GM_background = pygame.image.load('over.png')

#Large Font (Game Over/Thank You)
L_font = pygame.font.Font('cute text.ttf', 100)

#Medium Font (Win/Pause)
M_font = pygame.font.Font('cute text.ttf', 50)

#Small Font (Restart)
S_font = pygame.font.Font('cute text.ttf', 25)

#Background Music
mixer.music.load('beach.wav')
mixer.music.play(-1)

#Caption & Icon
pygame.display.set_caption("Salve o Oceano")
icon = pygame.image.load('icon.png')
pygame.display.set_icon(icon)

#Fact Displays
fact1 = pygame.image.load('Fact1.png')
fact2 = pygame.image.load('Fact2.png')
fact3 = pygame.image.load('Fact3.png')
fact4 = pygame.image.load('Fact4.png')
fact5 = pygame.image.load('Fact5.png')


#Player
playerImg = pygame.image.load('trash_bag.png')
playerX = 500
playerY = 500
playerX_change = 0

#Trash
trashImg = []
trashX = []
trashY = []
trashX_change = []
trashY_change = []
num_of_trash = 4

#Counters
score_value = 0
lost_trash = 0
fact_count = 0

#Array for Trash
for i in range (num_of_trash):
    trashImg.append(pygame.image.load('trash.png'))
    trashX.append(random.randint(0, 850))
    trashY.append(random.randint(0, 300))
    trashX_change.append(2)
    trashY_change.append(2)


def player(x, y):
    screen.blit(playerImg, (x, y))

def updateDis():
    screen.blit(background, (0,0))
    thanks_text()
    pygame.display.update()

def show_score():
    score = M_font.render("Pontuação: " + str(score_value), True, (6, 57, 112))
    screen.blit(score, (20, 20))

def show_trash_score():
    Tscore = S_font.render("Lixo solto: " + str(lost_trash), True, (6, 57, 112))
    screen.blit(Tscore, (20, 75))

def game_over_text():
    over_text = L_font.render("GAME OVER!!!", True, (253,59,50))
    screen.blit(over_text, (235, 225))

def winning_text():
    win_text = M_font.render("VOCÊ SALVOU O OCEANO!", True, (6,57,112))
    screen.blit(win_text, (235, 300))
    

    
def instruction_text():
    play_text = M_font.render('- Impeça que o lixo chegue ao oceano.', True, (6,57,112))
    how_text = M_font.render('- Como fazer...', True, (6,57,112))
    how_text2 = M_font.render('Vitória: Marque 5000 pontos e não perca!', True, (6,57,112))
    how_text3 = M_font.render('mais de 50 lixos', True, (6,57,112))
    how_text4 = M_font.render('Perder: Marcar 50 pontos de lixo solto.', True, (6,57,112))
    c_text = S_font.render('Precione C para continuar.', True, (6, 57, 112))
    screen.blit(play_text, (20, 150))
    screen.blit(how_text, (20, 250))
    screen.blit(how_text2, (300, 300))
    screen.blit(how_text3, (350, 360))
    screen.blit(how_text4, (300, 425))
    screen.blit(c_text, (750, 650))

def paused_text():
    p_text = L_font.render("Pausado!", True, (6,57,112))
    p_textB = S_font.render("Pressione C para continuar ou Q para sair." , True, (6,57,112))
    screen.blit(p_text, (325, 250))
    screen.blit(p_textB, (325, 650))

def restart_text():
    r_text = M_font.render("Você gostaria de jogar novamente?", True, (6,57,112))
    r_textB = S_font.render("Pressione Y para continuar ou N para sair.", True, (6,57,112))
    screen.blit(r_text, (150, 250))
    screen.blit(r_textB, (315, 650))

def thanks_text():
    ty_text = L_font.render("Obrigado", True, (6,57,112))
    tyB_text = L_font.render("para jogar!", True, (6,57,112))
    tyBB_text = S_font.render("~ Ashley e Charley!", True, (6,57,112))
    screen.blit(ty_text, (235, 125))
    screen.blit(tyB_text, (235, 325))
    screen.blit(tyBB_text, (635, 525))

def trash(x, y, i):
    screen.blit(trashImg[i], (x, y))

def isCollision(trashX, trashY, playerX, playerY):
    distance = (math.sqrt(math.pow((trashX - playerX), 2) + math.pow((trashY - playerY), 2)))/2
    if distance <= 85 and trashX >= playerX:
        return True
    else:
        return False

def Instruction_Screen():
    paused = True
    while paused:
        for event in pygame.event.get():
            screen.blit(IN_background, (0,0))
            instruction_text()
            pygame.display.update()
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_c:
                    paused = False
                if event.key == pygame.K_q:
                   pygame.quit()
                   sys.exit()

def preGame_Screen():
    paused = True
    while paused:
        for event in pygame.event.get():
            screen.blit(PG_background, (0,0))
            pygame.display.update()
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_c:
                    paused = False
                if event.key == pygame.K_q:
                   pygame.quit()
                   sys.exit()

def pause():
    paused = True
    while paused:
        for event in pygame.event.get():
            screen.blit(background, (0,0))
            paused_text()
            pygame.display.update()
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_c:
                    paused = False
                if event.key == pygame.K_q:
                   pygame.quit()
                   sys.exit()
def pause1():
    paused = True
    while paused:
        for event in pygame.event.get():
            screen.blit(fact1, (0,0))
            pygame.display.update()
            
            if event.type == pygame.QUIT:
                pygame.quit
                quit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_c:
                    paused = False
                if event.key == pygame.K_q:
                   pygame.quit()
                   sys.exit()
                   
def pause2():
    paused = True
    while paused:
        for event in pygame.event.get():
            screen.blit(fact2, (0,0))
            pygame.display.update()
            
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_c:
                    paused = False
                if event.key == pygame.K_q:
                   pygame.quit()
                   sys.exit()
                   
def pause3():
    paused = True
    while paused:
        for event in pygame.event.get():
            screen.blit(fact3, (0,0))
            pygame.display.update()
            
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_c:
                    paused = False
                if event.key == pygame.K_q:
                   pygame.quit()
                   sys.exit()
                   
def pause4():
    paused = True
    while paused:
        for event in pygame.event.get():
            screen.blit(fact4, (0,0))
            pygame.display.update()
            
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_c:
                    paused = False
                if event.key == pygame.K_q:
                   pygame.quit()
                   sys.exit()
                   
def pause5():
    paused = True
    while paused:
        for event in pygame.event.get():
            screen.blit(fact5, (0,0))
            pygame.display.update()
            
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_c:
                    paused = False
                if event.key == pygame.K_q:
                   pygame.quit()
                   sys.exit()
                   
#Key Instructions
running = True
Instruction_Screen()
time.sleep(0.5)
preGame_Screen()
time.sleep(1)

#Game Loop
while running:
    screen.fill((0,0,0))
    screen.blit(background, (0,0))
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
#Movements
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_LEFT:
                playerX_change = -4
            if event.key == pygame.K_RIGHT:
                    playerX_change = 4
            elif event.key == pygame.K_p:
                    pause()
            elif event.key == pygame.K_q:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYUP:
                if event.key == pygame.K_LEFT or event.key == pygame.K_RIGHT:
                    playerX_change = 0
    playerX += playerX_change
    if playerX <= -200:
        playerX = -200
    elif playerX >= 750:
        playerX = 750
#Trash Movements
    for i in range(num_of_trash):
        trashY[i] += trashY_change[i]
        if trashY[i] <= 0:
            trashY_change[i] = 1
            trashX[i] += trashX_change[i]
        elif trashY[i] >= 710:
            trashY[i] = -5
            trashX[i] = random.randint(0, 850)
            lost_trash += 5
            if score_value:
                score_value -= 50
#Losing Function
        if lost_trash >= 50:
            pygame.mixer.music.stop()
            for j in range (num_of_trash):
                trashY[j] = -1000
            playerX = 350
            losing_Sound = mixer.Sound('losing.wav')
            losing_Sound.play()
#Winning Function
        if score_value >= 5000:
            pygame.mixer.music.stop()
            for j in range (num_of_trash):
                trashY[j] = -1000
            playerX = 350
            winning_Sound = mixer.Sound('winning.wav')
            winning_Sound.play()
#Restart
        option = True
        if score_value >= 5000 or lost_trash >= 50:
            atualizar_pontuacao(nome_jogador, score_value)
            mostrar_ranking()
            if lost_trash >= 50:
                screen.blit(GM_background, (0,0))
                pygame.display.update()
                time.sleep(3)
            else:
                screen.blit(background, (0,0))
                winning_text()
                pygame.display.update()
                time.sleep(3)
            while option:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit()
                        sys.exit()
                    if event.type == pygame.KEYDOWN:
                        if event.key == pygame.K_y:
                            option = False
                            score_value = 0
                            fact_count = 0
                            lost_trash = 0
                            playerX = 500
                            playerY = 500
                            pygame.mixer.music.play()
                            for j in range(num_of_trash):
                                trashY[j] = random.randint(0, 350)
                        if event.key == pygame.K_n:
                            screen.blit(background, (0,0))
                            thanks_text()
                            pygame.display.update()
                            time.sleep(2)
                            pygame.quit()
                            sys.exit()
                            
                screen.blit(background, (0,0))
                restart_text()
                pygame.display.update()
#Fact Display
        if score_value >= 1000 and fact_count < 1:
            pause1()
            fact_count += 1
        if score_value >= 2000 and fact_count < 2:
            pause2()
            fact_count += 1
        if score_value >= 3000 and fact_count < 3:
            pause3()
            fact_count += 1
        if score_value >= 4000 and fact_count < 4:
            pause4()
            fact_count += 1
#Catching Trash
        collision = isCollision(trashX[i], trashY[i], playerX, playerY)
        if collision:
            trashX[i] = random.randint(0, 850)
            trashY[i] = 0
            score_value += 50
            trash_Sound = mixer.Sound('trash.wav')
            trash_Sound.play()
        trash(trashX[i], trashY[i], i)

    player(playerX, playerY)
    show_score()
    show_trash_score()
    pygame.display.update()

    def mostrar_ranking():
        ranking = obter_ranking()
        font_titulo = pygame.font.Font('cute text.ttf', 60)
        font_texto = pygame.font.Font('cute text.ttf', 30)
        font_info = pygame.font.Font('cute text.ttf', 25)

        esperando = True
        clock = pygame.time.Clock()

        while esperando:
            screen.fill((255, 255, 255))

            # Título
            titulo = font_titulo.render("🏆 Ranking de Jogadores 🏆", True, (6, 57, 112))
            screen.blit(titulo, (150, 80))

            # Lista de jogadores
            y = 200
            if not ranking:
                sem_jogadores = font_texto.render("Nenhum jogador registrado ainda.", True, (6, 57, 112))
                screen.blit(sem_jogadores, (250, y))
            else:
                for i, (nome, pontuacao) in enumerate(ranking[:10]):  # top 10
                    texto = font_texto.render(f"{i+1}. {nome} — {pontuacao} pontos", True, (6, 57, 112))
                    screen.blit(texto, (280, y))
                    y += 45

            # Instruções
            info = font_info.render("Pressione ENTER para continuar ou ESC para sair", True, (80, 80, 80))
            screen.blit(info, (250, 620))

            pygame.display.update()

            # Loop de eventos
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif event.type == pygame.KEYDOWN:
                    if event.key in (pygame.K_RETURN, pygame.K_KP_ENTER):  # Enter principal ou do teclado numérico
                        esperando = False
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()

            clock.tick(30)


#Quit Game
pygame.quit()
