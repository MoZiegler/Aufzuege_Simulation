import random
from collections import Counter
import Personen
#import Stockwerke
from config import *

class Aufzug():
    """gewichtskapazitaet = 1000 #kg
    personenkapazitaet = 10 #anzahl
    breite = 2 #meter
    geschwindigkeit = 0.5 #meter/sec
    tuergeschwindigkeit= 5.0 #sec
    personenliste = []
    x_rang = 0
    y_pos = 0
    strategie = 'random'"""


    def __init__(self, index=0, stockwerk=0) -> None:
        self.gewichtskapazitaet = 1000 #kg
        self.personenkapazitaet = 10 #anzahl
        self.geladenes_gewicht = 0
        self.breite = 2 #meter
        self.geschwindigkeit = 0.5/FPS #meter/sec
        self.tuergeschwindigkeit= 0.5/FPS #sec
        self.personenliste = []
        self.x_rang = index
        self.y_pos = 0
        self.stockwerk = stockwerk
        self.zielstockwerk = 0
        self.strategie = STRATEGIE
        self.aufwaerts = True
        self.tuer_offen = False
        self.tuer_breite = 0  # Initiale Türbreite (geschlossen)
        self.max_tuer_breite = self.breite / 2

    #nachher mit strategie, hier random:
    def selfspawn(self):
        pass
    
    # Tür schließen 
    def closeDoor(self):
        self.tuer_breite = max(0, self.tuer_breite - self.tuergeschwindigkeit)
        if abs(0 - self.tuer_breite) <= 0.001:
            self.tuer_offen = False
        return

    # Tür öffnen
    def openDoor(self):
        self.tuer_breite = min(self.max_tuer_breite, self.tuer_breite + self.tuergeschwindigkeit)
        if abs(self.max_tuer_breite - self.tuer_breite) <= 0.00001:
            self.tuer_offen = True
        return

    # Versuche, alle wartenden Personen aufzunehmen:
    def personenaufnehmen(self, stockwerk):
        for i, p in enumerate(stockwerk.personenliste):
            # Personen aufnehmen, solange Kapazität nicht überschritten:
            if p.wartet and (self.geladenes_gewicht + p.gewicht <= self.gewichtskapazitaet) and (len(self.personenliste)+1 <= self.personenkapazitaet) :
                self.personenliste.append(stockwerk.personenliste.pop(i))
                self.geladenes_gewicht = self.geladenes_gewicht + p.gewicht
                #p.wartet = False # remove?
            else:
                break
            # ohne Kapazitätsgrenze:
            """if p.wartet :
                self.personenliste.append(stockwerk.personenliste.pop(i))
                p.wartet = False # remove?
            else:
                break"""
            
        return

    # 
    def personenrauslassen(self, stockwerk):
        for i, p in enumerate(self.personenliste):
            if p.zielstockwerk == stockwerk.index:
                p.despawn_normal()
                stockwerk.personenliste.append(self.personenliste.pop(i))

    def move(self):
        if self.aufwaerts:
            if self.y_pos + self.geschwindigkeit > self.zielstockwerk * STOCKWERKHOEHE:
                self.y_pos = self.zielstockwerk * STOCKWERKHOEHE
            else:
                self.y_pos = min(self.y_pos + self.geschwindigkeit, (STOCKWERKE-1) * STOCKWERKHOEHE)
            if self.y_pos + self.geschwindigkeit > (STOCKWERKE-1) * STOCKWERKHOEHE:
                self.aufwaerts = False
        else:
            if self.y_pos - self.geschwindigkeit < self.zielstockwerk * STOCKWERKHOEHE:
                self.y_pos = self.zielstockwerk * STOCKWERKHOEHE
            else:
                self.y_pos = max(self.y_pos - self.geschwindigkeit, 0)
            if self.y_pos - self.geschwindigkeit < 0:
                self.aufwaerts = True
        pass

    def exitFloor(self, index: int, stockwerk):
        self.stockwerk = None
        return stockwerk.aufzugliste.pop(index)

    
    def enterTargetFloor(self, index, freieAufzugsliste: list, stockwerkliste: list):
        #print(self.stockwerk, self.zielstockwerk, stockwerkliste[self.zielstockwerk].index, self.y_pos, stockwerkliste[self.zielstockwerk].index* STOCKWERKHOEHE)
        self.stockwerk = self.zielstockwerk
        self.y_pos = stockwerkliste[self.zielstockwerk].index * STOCKWERKHOEHE
        stockwerkliste[self.zielstockwerk].aufzugliste.append(freieAufzugsliste.pop(index))
        """self.stockwerk = None
        return stockwerk.aufzugliste.pop(index)"""
        return

    def chooseTarget(self, startstockwerk: int, stockwerkliste):
        if self.strategie == 'random':
            self.zielstockwerk = random.choice([i for i in stockwerkliste if i != startstockwerk])
        if self.strategie == 'alle':
            """if startstockwerk == stockwerkliste[0]:
                self.aufwaerts = True
            if startstockwerk == stockwerkliste[-1]:
                self.aufwaerts = False"""
            if self.aufwaerts and startstockwerk < stockwerkliste[-1]:
                self.zielstockwerk = startstockwerk + 1
            if not self.aufwaerts and startstockwerk > stockwerkliste[0]:
                self.zielstockwerk = startstockwerk - 1
        if self.strategie == 'demokratisch':
            votes = [p.zielstockwerk for p in self.personenliste]
            # https://stackoverflow.com/questions/1518522/find-the-most-common-element-in-a-list
            #self.zielstockwerk = max(set(votes), key=votes.count)
            c = Counter(votes)
            self.zielstockwerk = c.most_common(1)[0][0]

        # versus snap:
        if self.zielstockwerk < startstockwerk:
            self.aufwaerts = False
        if self.zielstockwerk > startstockwerk:
            self.aufwaerts = True
    
    # Sind wir am Ziel angekommen?:
    def checkFloor(self) -> bool:
        if abs(self.y_pos - (self.zielstockwerk * STOCKWERKHOEHE)) <= 0.00001:
            return True
        else:
            return False

    # stop:
    def stop(self):
        pass

    def to_string(self):
        return "Aufzugsposition: x:"+str(self.x_rang)+" y:"+str(self.y_pos)


class kleinerAufzug(Aufzug):
    def __init__(self, index=0, stockwerk=0) -> None:
        super().__init__(index, stockwerk)
        self.gewichtskapazitaet = 1125 #kg
        self.personenkapazitaet = 15 #anzahl
        self.breite = 1.5 #meter
        self.geschwindigkeit = 1.0/FPS #meter/sec
        self.tuer_breite = 0  # Initiale Türbreite (geschlossen)
        self.max_tuer_breite = self.breite / 2

class grosserAufzug(Aufzug):
    def __init__(self, index=0, stockwerk=0) -> None:
        super().__init__(index, stockwerk)
        self.gewichtskapazitaet = 2550 #kg
        self.personenkapazitaet = 34 #anzahl
        self.breite = 2.0 #meter
        self.geschwindigkeit = 0.63/FPS #meter/sec
        self.tuer_breite = 0  # Initiale Türbreite (geschlossen)
        self.max_tuer_breite = self.breite / 2

if __name__ == "__main__":
    A = Aufzug()
    B = kleinerAufzug()
    C = grosserAufzug()
    print(A.gewichtskapazitaet, B.gewichtskapazitaet, C.gewichtskapazitaet)
    print(A.to_string())