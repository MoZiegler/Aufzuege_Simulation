import time
import random

import Stockwerke
import Aufzuege
import Personen
import Statistik

STOCKWERKE = 6
AUFZUEGE = 3
LAUFZEIT = 60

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
            a = self.Stockwerke[0].spawnAufzug(stockwerkindex=0)
            self.Aufzuege.append(a)
        #Eine Person pro Stockwerk spawnen
        for i in range(STOCKWERKE):
            p = self.Stockwerke[i].spawnPerson(stockwerkezahl=STOCKWERKE)
            self.Personen.append(p)

    def to_sting(self) -> str:
        s = ''
        for i in range(STOCKWERKE):
            s += self.Stockwerke[i].to_string()
            s += '\n'
        s += self.stat.to_string()
        return s


    def one_sec_loop(self, laufzeit):
            for sec in range(laufzeit):
                print(sec)
                time.sleep(1)

                #alle 10 sekunden, Personen zufällig spawnen:
                if sec % 10 == 0:
                    i = random.choice([i for i in range(STOCKWERKE)])
                    pi = self.Stockwerke[i].spawnPerson(STOCKWERKE)
                    self.Personen.append(pi)

    def draw():
        pass
    
if __name__ == "__main__":
    c = Controller()
    c.one_sec_loop(laufzeit=10)
    print(c.to_sting())
    
