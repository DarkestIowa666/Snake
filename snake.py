# El importe de las librerías
import pygame
import time
import random

superpowerconseguido = False
# Tamaño de ventana
window_x = 720
window_y = 480
# Dgb123*aaAa
# DIFICULTAD DE LA SERPIENTE, TIENES QUE PONERLO A MANO (VALORES RECOMENDADOS 1 A 3, EVITA EL 0)
dificultad = 2
# Velocidad de la serpiente
snake_speed = 10+5*dificultad
# Definición de colores
black = pygame.Color(0, 0, 0)
white = pygame.Color(255, 255, 255)
red = pygame.Color(255, 0, 0)
orange = pygame.Color(255,165,0)
yellow = pygame.Color(255,255,0)
green = pygame.Color(0, 255, 0)
darkblue = pygame.Color(0,255,255)
blue = pygame.Color(0, 0, 255)
purple = pygame.Color(75,0,130)
pink = pygame.Color(255,0,255)

 
# Inicio del juego
pygame.init()
 
# Incialización de la ventana
pygame.display.set_caption('GeeksforGeeks Snakes')
game_window = pygame.display.set_mode((window_x, window_y))
 
# Controlador de FPS
fps = pygame.time.Clock()
 
# Definición de la posición de la serpiente por defecto
snake_position = [100, 50]
 
# Definición de los cuatro primeros bloques de la serpiente
snake_body = [[100, 50],
              [90, 50],
              [80, 50],
              [70, 50]
              ]

# Posición de la fruta
fruit_position = [random.randrange(1, (window_x//10)) * 10, 
                  random.randrange(1, (window_y//10)) * 10]

fruit_spawn = True

# Posición de la superPill
superpower_position = [random.randrange(1, (window_x//10)) * 10, 
                  random.randrange(1, (window_y//10)) * 10]
superpower_spawn = True
 
# Establecer la dirección predeterminada de la serpiente "hacia adelante"
# right
direction = 'RIGHT'
change_to = direction
 
# puntuación inicial
score = 0
sound1 = pygame.mixer.Sound("snakemusic\Mixdown\SnakeaBase.wav")
sound2 = pygame.mixer.Sound("snakemusic\Mixdown\SnakeSuperPower.wav")
sound3 = pygame.mixer.Sound("snakefxs/fxrecortado.mp3")
fpscount = 0
# Muestra de la puntuación
def show_score(choice, color, font, size):
   
    # Creación del objeto "Fuente"
    score_font = pygame.font.SysFont(font, size)
     
    # Crear el objeto "Superficie de visualización"
    # score_surface
    score_surface = score_font.render('Score : ' + str(score), True, color)
     
    # Crear un objeto rectangular para el texto
    # surface object
    score_rect = score_surface.get_rect()
     
    # El texto mostrado
    game_window.blit(score_surface, score_rect)
 
# Función de final del juego
def game_over():
   
    # Creación de objeto de fuente de letra
    my_font = pygame.font.SysFont('times new roman', 50)
    # Registrar Records
    if (dificultad == 1):
        recordFacillectura = open("./record/recordFacil.txt", 'r')
        mejorPuntuacion = int(recordFacillectura.read())
        recordFacillectura.close()
        if (score > mejorPuntuacion):
            recordFacilescritura = open("./record/recordFacil.txt", 'w')
            recordFacilescritura.write(str(score))
            recordFacilescritura.close()
    elif (dificultad == 2):
        recordMediolectura = open("./record/recordMedio.txt", 'r')
        mejorPuntuacion = int(recordMediolectura.read())
        recordMediolectura.close()
        if (score > mejorPuntuacion):
            recordMedioescritura = open("./record/recordMedio.txt", 'w')
            recordMedioescritura.write(str(score))
            recordMedioescritura.close()
    elif (dificultad == 3):
        recordDificillectura = open("./record/recordDificil.txt", 'r')
        mejorPuntuacion = int(recordDificillectura.read())
        recordDificillectura.close()
        if (score > mejorPuntuacion):
            recordDificilescritura = open("./record/recordDificil.txt", 'w')
            recordDificilescritura.write(str(score))
            recordDificilescritura.close()
    elif (dificultad == 4):
        recordExpertolectura = open("./record/recordExperto.txt", 'r')
        mejorPuntuacion = int(recordExpertolectura.read())
        recordExpertolectura.close()
        if (score > mejorPuntuacion):
            recordExpertoescritura = open("./record/recordExperto.txt", 'w')
            recordExpertoescritura.write(str(score))
            recordExpertoescritura.close()
    # Un objeto de superficie para el texto que se mostrará
    if score > mejorPuntuacion:
        line1 = my_font.render('Your Score is: ' + str(score), True, yellow)
        line2 = my_font.render('New Best Score: ' + str(score), True, green)
        game_over_surface = pygame.Surface((1000,1000))
        game_over_surface.blit(line1, (325, 0))
        game_over_surface.blit(line2, (300, 120))
    else:
        line1 = my_font.render('Your Score is: ' + str(score), True, red)
        line2 = my_font.render('Your Best Score is: ' + str(mejorPuntuacion), True, green)
        game_over_surface = pygame.Surface((1000,1000))
        game_over_surface.blit(line1, (330, 0))
        game_over_surface.blit(line2, (260, 120))
    # Objeto rectangular para el texto 
    # Objeto de superficie
    game_over_rect = game_over_surface.get_rect()
     
    # Establece la posición del texto
    game_over_rect.midtop = (window_x/2, window_y/4)
     
    # Dibujado del texto en pantalla
    game_window.blit(game_over_surface, game_over_rect)
    pygame.display.flip()
    
    # Pausar el programa 4 segundos
    time.sleep(4)
     
    # Desactiva las librerías
    pygame.quit()
     
    # Cierra el programa
    quit()
 
framespoder = 0
sound2.set_volume(0)
# El Main
movimientoespecial = False
framescastigo = 0
aumentocastigo = 0
while True:
    if (framespoder <= 0):
        framescastigo = framescastigo + (60/snake_speed)
    movimientoespecial = False
    velocidadalprincipio = snake_speed
    if framespoder == 1400-(dificultad*200):
        print("¡ERES INMUNE, FRAMES RESTANTES: "+str(framespoder))
        mostraradvertencia = True
    elif framespoder > 0 and framespoder < 80 and mostraradvertencia == True:
        print("¡SE TE ESTÁ AGOTANDO LA INMUNIDAD, FRAMES: "+str(framespoder))
        mostraradvertencia = False
    if (fpscount == 0):
        sound1.play(-1)
        sound2.play(-1)
    if (framespoder > 0):
        sound2.set_volume(100.0)
        framespoder = framespoder - (60/snake_speed)
    else:
        sound2.set_volume(0)
        superpowerconseguido = False
    fpscount = fpscount + (60/snake_speed)
    #if (fpscount >= 5197-snake_speed*1.5):
    #    fpscount = 0
    #print(fpscount)
    # Gestiona los eventos relacionados con el pulsado de teclas
    for event in pygame.event.get():
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_UP:
                change_to = 'UP'
            if event.key == pygame.K_DOWN:
                change_to = 'DOWN'
            if event.key == pygame.K_LEFT:
                change_to = 'LEFT'
            if event.key == pygame.K_RIGHT:
                change_to = 'RIGHT'
 
    # Gestiona que debe ocurrir si dos teclas contrarias son pulsadas a la vez
    if change_to == 'UP' and direction != 'DOWN':
        direction = 'UP'
    if change_to == 'DOWN' and direction != 'UP':
        direction = 'DOWN'
    if change_to == 'LEFT' and direction != 'RIGHT':
        direction = 'LEFT'
    if change_to == 'RIGHT' and direction != 'LEFT':
        direction = 'RIGHT'
    
     # Con Inmunidad
    if (snake_position[0] < 0 and framespoder > 0):
        snake_position[0] = window_x-10
        movimientoespecial = True
    if (snake_position[0] > window_x-10 and framespoder > 0):
        snake_position[0] = 0
        movimientoespecial = True
    if (snake_position[1] < 0 and framespoder > 0):
        snake_position[1] = window_y-10
        movimientoespecial = True
    if (snake_position[1] > window_y-10 and framespoder > 0):
        snake_position[1] = 0
        movimientoespecial = True
            
    # Mueve la serpiente en función de la dirección 
    if (movimientoespecial == False):
        if direction == 'UP':
            snake_position[1] -= 10
        if direction == 'DOWN':   
            snake_position[1] += 10
        if direction == 'LEFT':
            snake_position[0] -= 10
        if direction == 'RIGHT':
            snake_position[0] += 10
        
    
    # Colisión con SuperPower
    snake_body.insert(0, list(snake_position))
    if snake_position[0] == superpower_position[0] and snake_position[1] == superpower_position[1] and (superpower_position[0] != 0 or superpower_position[1] != 0):
        superpower_spawn = False
        superpowerconseguido = True
        framespoder = 1400-(dificultad*200)
        sound3.play()
        #print("amarillorecogido")
        #game_window.fill(black)
    if superpower_spawn == False: 
        aleatorio = random.randint(1,333*dificultad)
        if  aleatorio == 333*dificultad and superpowerconseguido == False:
            superpower_position = [random.randrange(1, (window_x//10)) * 10, 
                            random.randrange(1, (window_y//10)) * 10]
            superpower_spawn = True
        else:
            superpower_position = [0, 
                            0]
        
    # Crecimiento de la serpiente y
    # Colisión con fruta
    
    if snake_position[0] == fruit_position[0] and snake_position[1] == fruit_position[1]:
        score += 10
        fruit_spawn = False
        framescastigo = 0
        sound3.play()
    else:
        snake_body.pop()
    if not fruit_spawn:
        fruit_position = [random.randrange(1, (window_x//10)) * 10, 
                          random.randrange(1, (window_y//10)) * 10]
    fruit_spawn = True
    game_window.fill(black)
    #Dibujado
    decidircolor = random.randint(1,8)
    aumentocastigo = int((framescastigo-(3000-(dificultad*500)))/(500-(dificultad*100)))
    if (aumentocastigo < 0):
        aumentocastigo = 0
    
    for pos in snake_body:
        if superpowerconseguido == False:
            if (aumentocastigo > 0):
                cantidadparpadeo = aumentocastigo
                if cantidadparpadeo > 10:
                    cantidadparpadeo = 10
                cantidadparpadeo = 10 - cantidadparpadeo
                if (framescastigo*snake_speed)/60 % 20+(2*cantidadparpadeo) <= 10+(cantidadparpadeo):
                    pygame.draw.rect(game_window, red,
                                pygame.Rect(pos[0], pos[1], 10, 10))
                else:
                    if (dificultad == 4):
                        pygame.draw.rect(game_window, red,
                                        pygame.Rect(pos[0], pos[1], 10, 10)) #black?
                    else:
                        pygame.draw.rect(game_window, green,
                                pygame.Rect(pos[0], pos[1], 10, 10))
            else:
                pygame.draw.rect(game_window, green,
                                pygame.Rect(pos[0], pos[1], 10, 10))
        else:
            """
            aleatorio = random.randint(1,8)
            if (aleatorio == 1):
                pygame.draw.rect(game_window, red,
                                pygame.Rect(pos[0], pos[1], 10, 10))
            if (aleatorio == 2):
                pygame.draw.rect(game_window, orange,
                                pygame.Rect(pos[0], pos[1], 10, 10))
            if (aleatorio == 3):
                pygame.draw.rect(game_window, yellow,
                                pygame.Rect(pos[0], pos[1], 10, 10))
            if (aleatorio == 4):
                pygame.draw.rect(game_window, green,
                                pygame.Rect(pos[0], pos[1], 10, 10))
            if (aleatorio == 5):
                pygame.draw.rect(game_window, blue,
                                pygame.Rect(pos[0], pos[1], 10, 10))
            if (aleatorio == 6):
                pygame.draw.rect(game_window, darkblue,
                                pygame.Rect(pos[0], pos[1], 10, 10))
            if (aleatorio == 7):
                pygame.draw.rect(game_window, purple,
                                pygame.Rect(pos[0], pos[1], 10, 10))
            if (aleatorio == 8):
                pygame.draw.rect(game_window, pink,
                                pygame.Rect(pos[0], pos[1], 10, 10))
            """
            if framespoder < 200 and framespoder%30 <= 6: 
                 pygame.draw.rect(game_window, green,
                            pygame.Rect(pos[0], pos[1], 10, 10))
            elif framespoder < 150 and framespoder%25 <=5: 
                 pygame.draw.rect(game_window, green,
                            pygame.Rect(pos[0], pos[1], 10, 10))
            elif framespoder < 100 and framespoder%20 <=4:
                  pygame.draw.rect(game_window, green,
                            pygame.Rect(pos[0], pos[1], 10, 10))
            elif framespoder < 50 and framespoder%10 <=3:
                 pygame.draw.rect(game_window, green,
                            pygame.Rect(pos[0], pos[1], 10, 10))
            else:
                if (decidircolor == 1):
                    pygame.draw.rect(game_window, red,
                                    pygame.Rect(pos[0], pos[1], 10, 10))
                if (decidircolor == 2):
                    pygame.draw.rect(game_window, orange,
                                    pygame.Rect(pos[0], pos[1], 10, 10))
                if (decidircolor == 3):
                    pygame.draw.rect(game_window, yellow,
                                    pygame.Rect(pos[0], pos[1], 10, 10))
                if (decidircolor == 4):
                    pygame.draw.rect(game_window, green,
                                    pygame.Rect(pos[0], pos[1], 10, 10))
                if (decidircolor == 5):
                    pygame.draw.rect(game_window, blue,
                                    pygame.Rect(pos[0], pos[1], 10, 10))
                if (decidircolor == 6):
                    pygame.draw.rect(game_window, darkblue,
                                    pygame.Rect(pos[0], pos[1], 10, 10))
                if (decidircolor == 7):
                    pygame.draw.rect(game_window, purple,
                                    pygame.Rect(pos[0], pos[1], 10, 10))
                if (decidircolor == 8):
                    pygame.draw.rect(game_window, pink,
                                    pygame.Rect(pos[0], pos[1], 10, 10))
                decidircolor = decidircolor+1
                if (decidircolor > 8):
                    decidircolor = 1
        pygame.draw.rect(game_window, yellow, pygame.Rect(
        superpower_position[0], superpower_position[1], 10, 10))

    pygame.draw.rect(game_window, white, pygame.Rect(
    fruit_position[0], fruit_position[1], 10, 10))
    # Condiciones para que se de el fin del juego
    if (snake_position[0] < 0 or snake_position[0] > window_x-10) and framespoder <= 0:
        game_over()
    if (snake_position[1] < 0 or snake_position[1] > window_y-10) and framespoder <= 0:
        game_over()
   
    # Otra condición: Que la serpiente se toque a sí misma
    for block in snake_body[1:]:
        if snake_position[0] == block[0] and snake_position[1] == block[1] and superpowerconseguido == False:
            game_over()
 
    # Muestreo de la puntuación continuamente
    show_score(1, white, 'times new roman', 20)
    
    
    # Refrescar la pantalla para que los cambios se vean
    pygame.display.update()
    
    #Aumento progresivo de la velocidad
    aumentoScore = 0
    if (score > 50):
        aumentoScore = 1
    if (score > 100):
        aumentoScore = 2
    if (score > 300):
        aumentoScore = 3
    if (score > 500):
        aumentoScore = 4
    if (score > 1000):
        aumentoScore = 5
    if (score > 3000):
        aumentoScore = 6
    if (score > 10000):
        aumentoScore = 7
    if (score > 100000):
        aumentoScore = 8
        
    aumento2Score = fpscount / (6000-dificultad*1000)
    aumento2Score = int(aumento2Score)
    
    aumentototalVelocidad = aumentoScore + aumento2Score
    if (aumentototalVelocidad <= 90+(10*dificultad)):
        snake_speed = 10+5*dificultad + aumentototalVelocidad + aumentocastigo
    else:
        snake_speed = 100+5*dificultad + aumentocastigo
    
    if (velocidadalprincipio != snake_speed):
        print("¡LA VELOCIDAD HA SIDO AUMENTADA A "+str(snake_speed))
   # print(snake_speed)
    #snake_speed = 20 + aumentoScore*2
    #print(snake_speed)
    # Controla la tasa de refresco y la establece según la velocidad de la serpiente.
    fps.tick(snake_speed)