import time
import random

import Stockwerke
import Aufzuege
import Personen
import Statistik
import View

STOCKWERKE = 4
AUFZUEGE = 3
LAUFZEIT = 10

class Controller():
    def __init__(self) -> None:
        self.Stockwerke = []
        self.Aufzuege = []
        self.Personen = []
        self.stat = Statistik.Statistik()

        #stockwerke spawnen:
        for i in range(STOCKWERKE):
            s = Stockwerke.Stockwerk(stat=self.stat, index=i)
            self.Stockwerke.append(s)
        #Aufzüge im EG spawnen
        for i in range(AUFZUEGE):
            a = None
            a= self.Stockwerke[0].spawnAufzug(x_rang=i, stockwerkindex=0)
            """if i != 1:
                a = self.Stockwerke[0].spawnKleinerAufzug(x_rang=i, stockwerkindex=0)
            else:
                a = self.Stockwerke[0].spawnGrosserAufzug(x_rang=i, stockwerkindex=0)"""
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
            for sec in range(laufzeit):
                #print(sec)
                
                #alle 10 sekunden, Personen zufällig spawnen:
                if sec % 10 == 0:
                    i = random.choice([i for i in range(STOCKWERKE)])
                    pi = self.Stockwerke[i].spawnPerson(STOCKWERKE)
                    self.Personen.append(pi)

                self.view.draw()
                time.sleep(1)
            
            self.view.quit()


    def draw():
        pass
    
if __name__ == "__main__":
    c = Controller()
    c.one_sec_loop(laufzeit=LAUFZEIT)
    print(c.to_sting())