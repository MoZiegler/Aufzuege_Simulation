import sys
import pygame as pg
#import stddraw as draw

#init
pg.init()

FPS = 60
FramePerSec = pg.time.Clock()


draw.setPenColor(draw.RED)
x = 0.5
y = 0.5
v_x = 0.0
v_y = 0.0
masse = 100

while True:
    # Hier kommt dein Code hin!
    # -------------------------

    x += v_x
    y += v_y

    # -------------------------
    draw.filledCircle(x, y, 0.02)
    draw.show(33)
    draw.clear()

    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            sys.exit()
        elif event.type == pg