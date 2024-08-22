import pygame
import random
import sys

# Farben
WHITE = (255, 255, 255)
GRAY = (169, 169, 169)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)

STOCKWERKHOEHE = 2.5
STARTZONE = 3
ENDZONE = 1
BUFFER = 0.2
FPS = 60
PIXEL_PRO_METER = 50

LINIENFARBE = BLACK
LINIENDICKE = 2
AUFZUGFARBE = GRAY

class view():
    def __init__(self, stockwerkliste, aufzugliste, personenliste) -> None:
        self.stockwerkliste = stockwerkliste
        self.aufzugliste = aufzugliste
        self.personenliste = personenliste
        self.stockwerkezahl = len(stockwerkliste)

        # Bildschirmgröße: 100 pixel = 1 meter
        # 3m + Aufzugbreiten + je 20cm puffer 
        self.breite = self.berechne_Breite()
        
        # Stockwerke sind 2,50m hoch
        self.hoehe = self.stockwerkezahl*STOCKWERKHOEHE*PIXEL_PRO_METER + 2*BUFFER*PIXEL_PRO_METER
        
        # Initialisierung von Pygame
        pygame.init()
        self.screen = pygame.display.set_mode((self.breite, self.hoehe))
        pygame.display.set_caption("Aufzug Simulation Staudingerweg 7")
        self.screen.fill(WHITE)
        # Spielschleife
        self.clock = pygame.time.Clock()


        # Stockwerkpositionen, Aufzugpositionen
        self.stockwerkhoehen = [int((h*STOCKWERKHOEHE+STOCKWERKHOEHE+BUFFER)*PIXEL_PRO_METER) for h in reversed(range(self.stockwerkezahl))]
        self.aufzugpositionen = [int(((a.x_rang*a.breite+BUFFER)+STARTZONE)*PIXEL_PRO_METER) for a in self.aufzugliste]
        self.aufzugpositionen2 = [(a.x_rang, a.breite, BUFFER) for a in self.aufzugliste]
        self.aufzuglinkspositionen = [int(((a.x_rang*a.breite)+STARTZONE)*PIXEL_PRO_METER) if a.x_rang==0 else int((a.x_rang*(a.breite+BUFFER)+STARTZONE)*PIXEL_PRO_METER) for a in self.aufzugliste]
        self.aufzuegerechtsgrenze = self.aufzuglinkspositionen[-1] + int((self.aufzugliste[-1].breite + BUFFER)*PIXEL_PRO_METER)
        print("gesamthöhe:",self.hoehe,"höhen:",self.stockwerkhoehen)
        print("gesamtbreite:",self.breite,"aufzug-x-position:",self.aufzuglinkspositionen,"rechte grenze:",self.aufzuegerechtsgrenze)

    def berechne_Breite(self):
        w = STARTZONE*PIXEL_PRO_METER
        for a in self.aufzugliste:
            w += (a.breite + BUFFER)*PIXEL_PRO_METER
        w += ENDZONE*PIXEL_PRO_METER
        return w

    def draw(self):
        # Stockwerke zeichnen
        roof_height=BUFFER*PIXEL_PRO_METER
        ground_height = self.stockwerkhoehen[0]
        pygame.draw.line(self.screen, LINIENFARBE, (0, roof_height), (self.breite, roof_height), LINIENDICKE)
        for stockwerk in self.stockwerkhoehen:
            #print(self.hoehe, stockwerk)
            pygame.draw.line(self.screen, LINIENFARBE, (0, stockwerk), (self.breite, stockwerk), LINIENDICKE)

        # Aufzugabgrenzungslinien zeichnen
        #roof_height=BUFFER*PIXEL_PRO_METER
        #pygame.draw.line(self.screen, BLACK, (0, roof_height), (self.breite, roof_height), 2)
        for aufzug in self.aufzuglinkspositionen:
            #print(self.hoehe, stockwerk)
            pygame.draw.line(self.screen, LINIENFARBE, (aufzug, roof_height), (aufzug, ground_height), LINIENDICKE)
        pygame.draw.line(self.screen, LINIENFARBE, (self.aufzuegerechtsgrenze, roof_height), (self.aufzuegerechtsgrenze, ground_height), LINIENDICKE)

        # Aufzüge Zeichnen:
        for i, a in enumerate(self.aufzugliste):
            pygame.draw.rect(self.screen, GRAY, (self.aufzuglinkspositionen[i], a.y_pos*PIXEL_PRO_METER, a.breite, STOCKWERKHOEHE))

        # Ereignisse verarbeiten
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        
        # Bildschirm aktualisieren
        pygame.display.update()
        #self.clock.tick(FPS)
    
    def quit(self):
        pygame.quit()