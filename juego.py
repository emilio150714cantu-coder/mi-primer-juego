import pygame
import random
import time


pygame.init()
screen = pygame.display.set_mode((700,450))

pygame.display.set_caption('mi primer juego')

ejecutando = True
x = 350
y = 225
cuadro_x = random.randint(0,660)
cuadro_y = random.randint(0,360)
puntos = 0
inicio=time.time()
fuente = pygame.font.SysFont(None,40)
fuente2 = pygame.font.SysFont(None,700)
h_x = x
h_y = y





while ejecutando:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            ejecutando = False
    screen.fill((0,255,0))
    teclas=pygame.key.get_pressed()
    if teclas[pygame.K_d]:
        x += 7
    elif teclas[pygame.K_a]:
        x -= 7
    elif teclas[pygame.K_s]:
        y += 7
    elif teclas[pygame.K_w]:
        y -= 7
    
    if teclas[pygame.K_w] and teclas[pygame.K_d]:
        y -= 3.5
        x += 3.5
    elif teclas[pygame.K_w] and teclas[pygame.K_a]:
        y -= 3.5
        x -= 3.5
    elif teclas[pygame.K_s] and teclas[pygame.K_a]:
        y += 3.5
        x -= 3.5
    elif teclas[pygame.K_s] and teclas[pygame.K_d]:
        y += 3.5
        x += 3.5    

    pygame.draw.circle(screen, (0,255,255), (x,y), (20))
    pygame.draw.rect(screen, (255,0,0), (cuadro_x,cuadro_y,40,40))
    hitbox_circulo = pygame.Rect((h_x,h_y), (40,40))
    hitbox_cuadrado = pygame.Rect((cuadro_x,cuadro_y), (40,40))
    
    h_x = x-20
    h_y = y-20


    if x >= 700:
        x -= 17
    elif x <= 0:
        x += 17

    if y >= 450:
        y -= 17
    elif y <= 0:
        y += 17

    
    
    
    tiempo=int(time.time()-inicio)
    tiempo2 = ('tiempo: '),tiempo
    game_over = 'game over'

    respuesta=hitbox_circulo.colliderect(hitbox_cuadrado)

    if respuesta == True:
        cuadro_x = random.randint(0,660)
        cuadro_y = random.randint(0,360)
    
   
    texto =fuente.render(str(tiempo2), True, (0,0,0))
    texto_muerte = fuente2.render(str(game_over), True, (200,0,0))
    screen.blit(texto, (10,10))
    

    if tiempo == 30:
        screen.blit(texto_muerte, ())
    
    pygame.display.flip()
