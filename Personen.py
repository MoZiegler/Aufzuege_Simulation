import random
import time
import Statistik
import AufzuegeAI

from config import *

class Person():
    def __init__(self, ai: AufzuegeAI.AufzugAI, stat: Statistik.Statistik, startstockwerk=0, stockwerkezahl=2) -> None:
        self.startstockwerk = startstockwerk
        # random integer w/o startstockwerk: 
        # https://stackoverflow.com/questions/42999093/generate-random-number-in-range-excluding-some-numbers
        self.zielstockwerk = random.choice([i for i in range(stockwerkezahl) if i not in [startstockwerk]])
        self.gewicht = random.uniform(a=65, b=85) #random.gauss(mu=75, sigma=5.0)
        self.stehposition = random.uniform(a=-0.5, b=0.5)
        self.startzeit = time.time()
        self.endzeit = None
        self.genervtzeit = self.startzeit + random.randint(20,30)
        self.color = (random.randint(0,255), random.randint(0,255), random.randint(0,255))
        self.wartet = True
        self.stat = stat
        self.stat.increment_gesamt()
        self.ai = ai
        #self.aufzugrufknopf_druecken()
        self.existing = True
        self.x = STARTZONE/2
        self.geschwindigkeit = 2 #meter/s

    
    def spawn(self):
        pass
        """print(type(self.stat))
        self.stat.increment_gesamt()"""

    def despawn_normal(self):
        self.wartet = False
        self.startstockwerk = self.zielstockwerk
        self.stat.increment_befoerdert()
        dauer = time.time() - self.startzeit
        self.stat.append_dauer(dauer)
        return

    def despawn_genervt(self):
        self.wartet = False
        self.stat.increment_genervt()
        return

    # returns floor for the graphics in view.
    def aufzugrufknopf_druecken(self) -> (bool, bool):
        self.ai.increaseFloor(self.startstockwerk)
        # do more
        if self.zielstockwerk - self.startstockwerk >= 0:
            return True, False #aufwärstknopf drücken
        else: 
            return False, True #abwätsknopf drücken

    def stockwerktaste_betaetigen(self):
        return self.zielstockwerk
    
    def fade(self):
        speed = 20
        c = (max(0, (self.color[0] - speed/FPS)), max(0, (self.color[1] - speed/FPS)), max(0, (self.color[2] - speed/FPS)))
        #print(self.color, "->", c)
        self.color = c
        return
    
    def set_x(self, aufzugpos):
        self.x = aufzugpos

    def walk_out(self, gesamtbreite):
        if self.x < gesamtbreite:
            self.x = self.x + self.geschwindigkeit
        else:
            self.existing = False


    """def __repr__(self) -> str:
        return str("Farbe: "+str(self.color)+", Gewicht: "+str(self.gewicht))"""

if __name__ == "__main__":
    stat = Statistik.Statistik()
    andre = Person(stat, stockwerkezahl=3)
    moritz = Person(stat)
    print(andre.startzeit, andre.genervtzeit)
    print(type(andre.startzeit))
    print(andre.zielstockwerk)
    print(moritz.zielstockwerk)
    print(stat.to_string())