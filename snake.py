import pygame
import sys
import random

pygame.init()
TAMANO_CUADRO = 20
ANCHO, ALTO = 640, 480
pantalla = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Snake - Fase 4")
reloj = pygame.time.Clock()

NEGRO = (0, 0, 0)
VERDE = (0, 255, 0)
ROJO = (255, 0, 0)
BLANCO = (255, 255, 255)

fuente_puntos = pygame.font.SysFont("Arial", 25)

serpiente = [[100, 100], [80, 100], [60, 100]]
direccion = [TAMANO_CUADRO, 0]

comida = [random.randrange(0, ANCHO, TAMANO_CUADRO), random.randrange(0, ALTO, TAMANO_CUADRO)]
puntuacion = 0

while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        elif evento.type == pygame.KEYDOWN:
            if evento.key == pygame.K_UP and direccion != [0, TAMANO_CUADRO]:
                direccion = [0, -TAMANO_CUADRO]
            elif evento.key == pygame.K_DOWN and direccion != [0, -TAMANO_CUADRO]:
                direccion = [0, TAMANO_CUADRO]
            elif evento.key == pygame.K_LEFT and direccion != [TAMANO_CUADRO, 0]:
                direccion = [-TAMANO_CUADRO, 0]
            elif evento.key == pygame.K_RIGHT and direccion != [-TAMANO_CUADRO, 0]:
                direccion = [TAMANO_CUADRO, 0]

    nueva_cabeza = [serpiente[0][0] + direccion[0], serpiente[0][1] + direccion[1]]
    serpiente.insert(0, nueva_cabeza)

    if nueva_cabeza == comida:
        puntuacion += 10
        comida = [random.randrange(0, ANCHO, TAMANO_CUADRO), random.randrange(0, ALTO, TAMANO_CUADRO)]
    else:
        serpiente.pop()

    if (nueva_cabeza[0] < 0 or nueva_cabeza[0] >= ANCHO or
        nueva_cabeza[1] < 0 or nueva_cabeza[1] >= ALTO or
        nueva_cabeza in serpiente[1:]):
        print(f"¡Juego Terminado! Tu puntuación final fue: {puntuacion}")
        pygame.quit()
        sys.exit()

    pantalla.fill(NEGRO)
    for segmento in serpiente:
        pygame.draw.rect(pantalla, VERDE, pygame.Rect(segmento[0], segmento[1], TAMANO_CUADRO, TAMANO_CUADRO))
    pygame.draw.rect(pantalla, ROJO, pygame.Rect(comida[0], comida[1], TAMANO_CUADRO, TAMANO_CUADRO))
    marcador = fuente_puntos.render(f"Puntos: {puntuacion}", True, BLANCO)
    pantalla.blit(marcador, [10, 10])
    pygame.display.flip()
    reloj.tick(10)
