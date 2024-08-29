import Personen

import pygame
import pygame_widgets
from pygame_widgets.slider import Slider
from pygame_widgets.textbox import TextBox
#from pygame_widgets.slider import Slider
import random
import sys

from config import *

class view():
    def __init__(self, stockwerkliste, aufzugliste, personenliste) -> None:
        self.stockwerkliste = stockwerkliste
        self.aufzugliste = aufzugliste
        self.personenliste = personenliste
        self.stockwerkezahl = len(stockwerkliste)

        # Bildschirmgröße: 100 pixel = 1 meter
        # 3m + Aufzugbreiten + je 20cm puffer 
        self.breite = self.berechne_Breite() * PIXEL_PRO_METER
        
        # Stockwerke sind 2,50m hoch
        self.hoehe = self.stockwerkezahl*STOCKWERKHOEHE*PIXEL_PRO_METER + 2*BUFFER*PIXEL_PRO_METER + 2*SLIDERHOEHE*PIXEL_PRO_METER
        # Aufzug y_pos Modifizieren, :
        self.EG_hoehe = self.stockwerkezahl*STOCKWERKHOEHE*PIXEL_PRO_METER + 1*BUFFER*PIXEL_PRO_METER
        
        # Initialisierung von Pygame
        pygame.init()
        self.screen = pygame.display.set_mode((self.breite, self.hoehe))
        pygame.display.set_caption("Aufzug Simulation Staudingerweg 7, Strategie: "+STRATEGIE+" anfahren")
        self.screen.fill(WHITE)
        # Spielschleife
        self.clock = pygame.time.Clock()

        # Stockwerkpositionen, Aufzugpositionen
        self.stockwerkhoehen = [int((h*STOCKWERKHOEHE+STOCKWERKHOEHE+BUFFER)*PIXEL_PRO_METER) for h in reversed(range(self.stockwerkezahl))]
        #self.aufzugpositionen = [int(((a.x_rang*a.breite+BUFFER)+STARTZONE)*PIXEL_PRO_METER) for a in self.aufzugliste]
        #self.aufzugpositionen2 = [(a.x_rang, a.breite, BUFFER) for a in self.aufzugliste]
        #self.aufzuglinkspositionen = [int(((a.x_rang*a.breite)+STARTZONE)*PIXEL_PRO_METER) if a.x_rang==0 else int((a.x_rang*(a.breite+BUFFER)+STARTZONE)*PIXEL_PRO_METER) for a in self.aufzugliste]
        self.aufzuglinkspositionen = [int(STARTZONE*PIXEL_PRO_METER)]
        for a in self.aufzugliste:
            self.aufzuglinkspositionen.append( (self.aufzuglinkspositionen[-1] + (a.breite+BUFFER)*PIXEL_PRO_METER) )
        self.aufzuegerechtsgrenze = self.aufzuglinkspositionen[-1] #+ int((self.aufzugliste[-1].breite + BUFFER)*PIXEL_PRO_METER)
        #print("gesamthöhe:",self.hoehe,"höhen:",self.stockwerkhoehen)
        #print("gesamtbreite:",self.breite,"aufzug-x-position:",self.aufzuglinkspositionen,"rechte grenze:",self.aufzuegerechtsgrenze)

        self.rufknopfbetaetigungsliste = [(False, False) for i in range(STOCKWERKE)]

        # Font für Stockwerke
        self.fontsize = round(32*(PIXEL_PRO_METER/100))
        self.font = pygame.font.Font('freesansbold.ttf', self.fontsize)

        # Fahrstuhlmusik
        self.music = pygame.mixer.music.load('Elevator_Music_1_hour.mp3')
        pygame.mixer.music.play()

        # Schieberegler
        self.slider = Slider(self.screen, BUFFER*PIXEL_PRO_METER, int(self.hoehe-SLIDERHOEHE*PIXEL_PRO_METER*2), int(self.breite-BUFFER*PIXEL_PRO_METER*2-BUFFER*PIXEL_PRO_METER*4), int(SLIDERHOEHE*PIXEL_PRO_METER), min=0, max=10, step=0.1, initial=1.0)
        self.output = TextBox(self.screen, int(self.breite-4*BUFFER*PIXEL_PRO_METER), int(self.hoehe-2*BUFFER*PIXEL_PRO_METER - 2*SLIDERHOEHE*PIXEL_PRO_METER), BUFFER*PIXEL_PRO_METER*4, BUFFER*PIXEL_PRO_METER*4, fontSize=self.fontsize)

    def get_aufzuglinkspos(self, index: int) -> float:
        return self.aufzuglinkspositionen[index]/PIXEL_PRO_METER

    def berechne_Breite(self):
        w = STARTZONE #*PIXEL_PRO_METER
        for a in self.aufzugliste:
            w += (a.breite + BUFFER) #*PIXEL_PRO_METER
        w += ENDZONE #*PIXEL_PRO_METER
        return w
    
    def drawPerson(self, p: Personen.Person, x, y):
        x = x # p.stehposition*PIXEL_PRO_METER
        fatness = (p.gewicht/75)**2
        #fatness = p.gewicht - 75
        #print(p.gewicht, fatness)
        x1 = x - PERSONENBREITE*PIXEL_PRO_METER*fatness 
        x2 = x + PERSONENBREITE*PIXEL_PRO_METER*fatness
        #height = PERSONENGROSSE*PIXEL_PRO_METER
        #width = PERSONENBREITE*PIXEL_PRO_METER
        y_kopf = y - PERSONENGROSSE*PIXEL_PRO_METER
        y_koerper = y
        kopfgroesse = KOPFGROESSE*PIXEL_PRO_METER
        pygame.draw.circle(self.screen, p.color, (x, y_kopf), kopfgroesse)
        pygame.draw.polygon(self.screen, p.color, ((x1,y_koerper), (x,y_kopf), (x2,y_koerper)))

    # nicht im bulk stehen:
    def drawPerson2():
        pass
    
    # Aufzugrufbetätigungssignal durch Personen anschalten:
    def signal_on(self, index: int, personensignal: (bool, bool)):
        self.rufknopfbetaetigungsliste[index] = (self.rufknopfbetaetigungsliste[index][0] or personensignal[0], self.rufknopfbetaetigungsliste[index][1] or personensignal[1])

    # Aufzugrufbetätigungssignal durch Aufzüge anschalten:
    def signal_off(self, index: int, aufzugsignal: (bool, bool)):
        #self.rufknopfbetaetigungsliste[index] = (self.rufknopfbetaetigungsliste[index][0] and aufzugsignal[0], self.rufknopfbetaetigungsliste[index][1] and aufzugsignal[1])
        self.rufknopfbetaetigungsliste[index] = (False, False)
        """for (i, t) in self.rufknopfbetaetigungsliste:
            print(now, t)
            if now - t >= 1:
                self.rufknopfbetaetigungsliste[i] = (False, 0)"""


    def draw(self):
        self.screen.fill(WHITE)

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

        # Signal einzeichnen:
        x = (STARTZONE-BUFFER*2)*PIXEL_PRO_METER
        for i in range(len(self.stockwerkhoehen)):
            pygame.draw.rect(self.screen, BLACK, (x, self.stockwerkhoehen[i]-1.2*PIXEL_PRO_METER, BUFFER*PIXEL_PRO_METER, BUFFER*2*PIXEL_PRO_METER), 2)
            #self.rufknopfbetaetigungsliste
            if self.rufknopfbetaetigungsliste[i][0]:
                pygame.draw.circle(self.screen, RED, (x+BUFFER*0.5*PIXEL_PRO_METER, self.stockwerkhoehen[i]-1.2*PIXEL_PRO_METER+SIGNALRADIUS), SIGNALRADIUS)
            else:
                pygame.draw.circle(self.screen, GRAY, (x+BUFFER*0.5*PIXEL_PRO_METER, self.stockwerkhoehen[i]-1.2*PIXEL_PRO_METER+SIGNALRADIUS), SIGNALRADIUS)
            if self.rufknopfbetaetigungsliste[i][1]:
                pygame.draw.circle(self.screen, RED, (x+BUFFER*0.5*PIXEL_PRO_METER, self.stockwerkhoehen[i]-1.2*PIXEL_PRO_METER+BUFFER*PIXEL_PRO_METER+SIGNALRADIUS), SIGNALRADIUS)
            else:
                pygame.draw.circle(self.screen, GRAY, (x+BUFFER*0.5*PIXEL_PRO_METER, self.stockwerkhoehen[i]-1.2*PIXEL_PRO_METER+BUFFER*PIXEL_PRO_METER+SIGNALRADIUS), SIGNALRADIUS)
        #print(self.rufknopfbetaetigungsliste)

        # Stockwerknamensschilder:
        x = (STARTZONE/2)*PIXEL_PRO_METER
        for i in range(len(self.stockwerkhoehen)):
            text = self.font.render(self.stockwerkliste[i].name, True, BLACK, WHITE)
            textRect = text.get_rect()
            y = self.stockwerkhoehen[i]-2.2*PIXEL_PRO_METER
            textRect.center = (x, y)
            self.screen.blit(text, textRect)

        # Aufzüge Zeichnen mit Passagieren:
        for i, a in enumerate(self.aufzugliste):
            height = (STOCKWERKHOEHE - BUFFER)*PIXEL_PRO_METER
            y_person = self.EG_hoehe - a.y_pos*PIXEL_PRO_METER
            y_elevator = y_person - height
            x = self.aufzuglinkspositionen[i] + 0.5*BUFFER*PIXEL_PRO_METER
            x_middle = x + a.breite*PIXEL_PRO_METER/2
            width = a.breite*PIXEL_PRO_METER
            door_width = (a.max_tuer_breite - a.tuer_breite) * PIXEL_PRO_METER
            pygame.draw.rect(self.screen, GRAY, (x, y_elevator, width, height))
            #print(x, y_elevator, width, height)
            # Türen zeichnen
            pygame.draw.rect(self.screen, BLACK, (x, y_elevator, door_width, height))
            pygame.draw.rect(self.screen, BLACK, (x + width - door_width, y_elevator, door_width, height))
            #print(x, y, door_width, height)
            
            #zuletzt Personen einzeichnen
            for j, p in enumerate(a.personenliste):
                #self.drawPerson(p, x_middle, y_person)
                self.drawPerson(p, p.x*PIXEL_PRO_METER, y_person)

        # Stockwerke zeichnen mit Reisenden:
        for i, s in enumerate(self.stockwerkliste):
            for j, p in enumerate(s.personenliste):
                """if p.wartet:
                    x = STARTZONE*0.5*PIXEL_PRO_METER
                else:
                    x = self.breite - (ENDZONE*0.5*PIXEL_PRO_METER)"""
                if p.existing:
                    self.drawPerson(p, x=p.x*PIXEL_PRO_METER, y=self.stockwerkhoehen[i])
            #print(s.personenliste)

        # Ereignisse verarbeiten
        events = pygame.event.get()
        for event in events:
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
        
        # Bildschirm aktualisieren
        self.output.setText("{:.1f}".format(self.slider.getValue()))
        pygame_widgets.update(events)
        pygame.display.update()
        #self.clock.tick(FPS)
    
    def quit(self):
        pygame.quit()