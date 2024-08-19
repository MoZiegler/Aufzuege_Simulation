import sys
import pygame as pg
#from pygame.locals import *

#init
pg.init()

FPS = 60
FramePerSec = pg.time.Clock()
#FPS = pygame.time.Clock()
#FPS.tick(60)

#Creating colors
BLUE  = (0, 0, 255)
RED   = (255, 0, 0)
GREEN = (0, 255, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)

point1 = (200, 300)
point2 = (300, 100)
point3 = (100, 200)

#Other Variables for use in the program
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600

#Create a white screen 
canvas = pg.display.set_mode((SCREEN_WIDTH,SCREEN_HEIGHT))
canvas.fill(WHITE)
pg.display.set_caption("Oh, Tannenbaum")

#Game loop begins
while True:
    # Code
    #pg.draw.line(DISPLAYSURF, RED, point1, point2, 10)
    #pg.draw.line(DISPLAYSURF, GREEN, point2, point3, 10)
    #pg.draw.line(DISPLAYSURF, BLUE, point3, point1, 10)
    pg.draw.polygon(canvas, (0, 100, 36), [(200, 300), (300, 400), (100, 400)])
    pg.draw.polygon(canvas, (0, 100, 36), [(200, 225), (300, 325), (100, 325)])
    pg.draw.polygon(canvas, (0, 100, 36), [(200, 150), (300, 250), (100, 250)])
    pg.draw.polygon(canvas, (150, 75, 36), [(175, 400), (225, 400), (225, 475), (175, 475)])
    # More Code
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()
    
    # display each loop
    pg.display.update()
