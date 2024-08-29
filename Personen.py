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
        self.zielstockwerk = 0
        if PENTHOUSE:
            self.zielstockwerk = random.choice([i for i in range(stockwerkezahl) if i not in [startstockwerk, STOCKWERKE-1]])
        else:
            self.zielstockwerk = random.choice([i for i in range(stockwerkezahl) if i not in [startstockwerk]])
        self.gewicht = random.uniform(a=65, b=85) #random.gauss(mu=75, sigma=5.0)
        self.stehposition = random.uniform(a=-0.5, b=0.5)
        self.startzeit = time.time()
        self.endzeit = None
        self.genervtzeit_start = self.startzeit + random.randint(20,30)
        self.genervtzeit_modifiziert = int(self.genervtzeit_start)
        self.color = (random.randint(0,255), random.randint(0,255), random.randint(0,255))
        self.wartet = True
        self.genervt = False
        self.stat = stat
        self.stat.increment_gesamt()
        self.ai = ai
        #self.aufzugrufknopf_druecken()
        self.existing = True
        self.x = STARTZONE*0.5 + self.stehposition
        self.aufzug_x = 0
        self.geschwindigkeit_start = 2/FPS #meter/s
        self.geschwindigkeit_modifiziert = 2/FPS #meter/s
        self.vip = False
    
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
        self.genervt = True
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
    
    def set_x(self, aufzugpos, aufzugbreite):
        self.x = (aufzugpos + 0.5*BUFFER)  + self.stehposition # + aufzugbreite/2

    def set_aufzug_x(self, aufzugpos, aufzugbreite):
        self.aufzug_x = (aufzugpos + 0.5*BUFFER)  + self.stehposition # + aufzugbreite/2
        
    def walk_out(self, gesamtbreite):
        if self.x <= gesamtbreite:
            self.x = self.x + self.geschwindigkeit_modifiziert
        else:
            self.existing = False

    def walk_in(self, aufzugpos, aufzugbreite):
        self.x = min(self.x + self.geschwindigkeit_modifiziert, self.aufzug_x)

    def walk_away(self):
        if self.x >= 0:
            self.x = self.x - self.geschwindigkeit_modifiziert
        else:
            self.existing = False
            
    def check_aufzugx(self) -> bool:
        if self.aufzug_x - self.x <= 0.0001:
            return True
        else:
            return False

    def modify_speed(self, slidervalue):
        self.geschwindigkeit_modifiziert = self.geschwindigkeit_start * slidervalue

    def modify_genervtzeit(self, slidervalue):
        self.genervtzeit_modifiziert = self.genervtzeit_start * slidervalue

    """def __repr__(self) -> str:
        return str("Farbe: "+str(self.color)+", Gewicht: "+str(self.gewicht))"""

class VIP(Person):
    def __init__(self, ai: AufzuegeAI.AufzugAI, stat: Statistik.Statistik, startstockwerk=0, stockwerkezahl=2) -> None:
        super().__init__(ai, stat, startstockwerk, stockwerkezahl)
        self.zielstockwerk = STOCKWERKE-1
        self.genervtzeit_start = self.startzeit + random.randint(90,100)
        self.genervtzeit_modifiziert = int(self.genervtzeit_start)
        self.color = (255, 255, 0)
        self.vip = True

    def walk_out(self, gesamtbreite):
        self.x = max(self.x - self.geschwindigkeit_modifiziert, gesamtbreite/2)
        if abs(self.x - gesamtbreite/2) <= 0.001:
            self.wartet = True
            self.genervtzeit_start = time.time() + random.randint(90,100)
            self.genervtzeit_modifiziert = int(self.genervtzeit_start)

    def despawn_vip(self):
        """self.wartet = True
        if self.zielstockwerk == STOCKWERKE-1:
            self.zielstockwerk = EG
            self.startstockwerk = STOCKWERKE-1
        if self.zielstockwerk == EG:
            self.zielstockwerk = STOCKWERKE-1
            self.startstockwerk = EG
        """
        self.stat.increment_befoerdert()
        dauer = time.time() - self.startzeit
        self.stat.append_dauer(dauer)
        return

    def despawn_genervt(self):
        self.wartet = False
        self.genervt = True
        self.stat.increment_genervt()
        return


if __name__ == "__main__":
    ai = AufzuegeAI.AufzugAI
    stat = Statistik.Statistik()
    andre = Person(ai, stat, stockwerkezahl=3)
    moritz = Person(ai, stat)
    print(andre.startzeit, andre.genervtzeit)
    print(type(andre.startzeit))
    print(andre.zielstockwerk)
    print(moritz.zielstockwerk)
    print(stat.to_string())