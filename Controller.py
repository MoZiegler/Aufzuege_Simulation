import time
import random

import Stockwerke
import Aufzuege
import Personen
import Statistik
import View
import AufzuegeAI

from config import *

class Controller():
    def __init__(self) -> None:
        self.Stockwerke = []
        self.Aufzuege = []
        self.FreieAufzuege = []
        self.Personen = []
        self.stat = Statistik.Statistik()
        self.ai = AufzuegeAI.AufzugAI(STOCKWERKE) # AufzuegeAI.AufzugAI(STOCKWERKE)

        #stockwerke spawnen:
        for i in range(STOCKWERKE):
            s = Stockwerke.Stockwerk(ai=self.ai, stat=self.stat, index=i)
            if i == EG:
                s.set_name('EG')
            self.Stockwerke.append(s)
        #kellergeschosse benennen:
        for i in [i for i in range(STOCKWERKE) if i<EG]:
            self.Stockwerke[i].set_name('K')
            
        #Aufzüge im EG spawnen
        for i in range(AUFZUEGE):
            a = None
            #a= self.Stockwerke[0].spawnAufzug(x_rang=i, stockwerkindex=0)
            if i != 0:
                a = self.Stockwerke[0].spawnKleinerAufzug(x_rang=i, stockwerkindex=0)
            else:
                a = self.Stockwerke[0].spawnGrosserAufzug(x_rang=i, stockwerkindex=0)
            self.Aufzuege.append(a)
        #Eine Person pro Stockwerk spawnen
        for i in range(STOCKWERKE):
            p = self.Stockwerke[i].spawnPerson(stockwerkezahl=STOCKWERKE)
            self.Personen.append(p)

        # initialisiere die View:
        self.view = View.view(stockwerkliste=self.Stockwerke, aufzugliste=self.Aufzuege, personenliste=self.Personen)

    def to_sting(self) -> str:
        s = ''
        for i in range(STOCKWERKE):
            s += self.Stockwerke[i].to_string()
            s += '\n'
        s += self.stat.to_string()
        return s


    def one_sec_loop(self, laufzeit):
            for frame in range(laufzeit):
                #print(sec)
                
                #alle 1 sekunden, Personen zufällig spawnen:
                if frame % (FPS) == 0:
                    i = random.choice([i for i in range(STOCKWERKE)])
                    pi = self.Stockwerke[i].spawnPerson(STOCKWERKE)
                    self.Personen.append(pi)
                #alle 2 sekunden, im 'EG' noch mehr Personen spawnen:
                if frame % (1.5*FPS) == 0:
                    for i in [s.index for s in self.Stockwerke if s.name =='EG']:
                        pi = self.Stockwerke[i].spawnPerson(STOCKWERKE)
                        self.Personen.append(pi)
                
                #Aufzüge, die nicht an Stockwerk angedockt sind:
                for i, a in enumerate(self.FreieAufzuege):
                    if a.tuer_offen:
                        a.closeDoor()
                    else:
                        if a.checkFloor():
                            # quick and dirty enterFloor function: assume well-ordered floors, 0=EG, 1=1st etc.
                            a.enterTargetFloor(i, self.FreieAufzuege, self.Stockwerke)
                        a.move()

                #Stockwerke mit angedockten Aufzügen und wartenden Personen:
                now = time.time()
                for i, s in enumerate(self.Stockwerke):

                    # angedockte Aufzüge im Stockwerk:
                    for j, a in enumerate(s.aufzugliste):
                        if not a.tuer_offen:
                            a.openDoor()
                        else:
                            if len(a.personenliste) > 0:
                                a.personenrauslassen(s)
                            a.personenaufnehmen(s)
                            # Die Priorität dieses Stockwerks senken
                            self.ai.clearFloor(i)
                            # Neues Zielstockwerk für den Aufzug bestimmen:
                            a.chooseTarget(startstockwerk=i, stockwerkliste=[s for s in range(STOCKWERKE)])
                            # Aufzug aus dem Stockwerk nehmen:
                            self.FreieAufzuege.append(a.exitFloor(j, s))
                    
                    # wartende Personen im Stockwerk:
                    for p in s.personenliste:
                        # nach 10 sec warten alle 2 sekunden die Taste betätigen.
                        if p.wartet and (now > p.startzeit+10) and (now - p.startzeit)%(FPS*2)==0:
                            p.aufzugrufknopf_druecken()
                        if p.wartet and now > p.genervtzeit:
                            p.despawn_genervt()


                # abgefertigete (despawnte) Personen:
                for p in self.Personen:
                    if not p.wartet:
                        p.fade()
                
                            

                self.view.draw()
                time.sleep(1/FPS)
            
            self.view.quit()


    def draw():
        pass
    
if __name__ == "__main__":
    c = Controller()
    c.one_sec_loop(laufzeit=LAUFZEIT)
    print(c.to_sting())