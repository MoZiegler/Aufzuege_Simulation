import random
from collections import Counter
from statistics import mode

import Personen
import AufzuegeAI

from config import *

class Aufzug():

    def __init__(self, ai: AufzuegeAI.AufzugAI, index=0, stockwerk=0) -> None:
        self.gewichtskapazitaet = 1000 #kg
        self.personenkapazitaet = 10 #anzahl
        self.geladenes_gewicht = 0
        self.breite = 2 #meter
        self.geschwindigkeit_start = 0.5/FPS #meter/sec
        self.geschwindigkeit_modifiziert = 0.5/FPS #meter/sec
        self.tuergeschwindigkeit_start = 0.5/FPS #meter/sec
        self.tuergeschwindigkeit_modifiziert = 0.5/FPS #meter/sec
        self.personenliste = []
        self.x_rang = index
        self.x_real = 0 #x position des aufzugs in metern, von der view gepasst
        self.y_pos = stockwerk*STOCKWERKHOEHE
        self.stockwerk = stockwerk
        self.zielstockwerk = 0
        self.strategie = STRATEGIE
        self.aufwaerts = True
        self.tuer_offen = False
        self.tuer_breite = 0  # Initiale Türbreite (geschlossen)
        self.max_tuer_breite = self.breite / 2
        self.ai = ai

    #nachher mit strategie, hier random:
    def selfspawn(self):
        pass
    
    # Tür schließen 
    def closeDoor(self):
        self.tuer_breite = max(0, self.tuer_breite - self.tuergeschwindigkeit_modifiziert)
        if abs(0 - self.tuer_breite) <= 0.001:
            self.tuer_offen = False
        return

    # Tür öffnen
    def openDoor(self):
        self.tuer_breite = min(self.max_tuer_breite, self.tuer_breite + self.tuergeschwindigkeit_modifiziert)
        if abs(self.max_tuer_breite - self.tuer_breite) <= 0.00001:
            self.tuer_offen = True
        return

    # Versuche, wartende nicht-VIP Personen aufzunehmen:
    def personenaufnehmen(self, stockwerk) -> (bool, bool):
        for i, p in enumerate(stockwerk.personenliste):
            # Nicht-VIP-Personen aufnehmen, solange Kapazität nicht überschritten:
            if not p.vip and p.wartet and (self.geladenes_gewicht + p.gewicht <= self.gewichtskapazitaet) and (len(self.personenliste)+1 <= self.personenkapazitaet) :
                self.personenliste.append(stockwerk.personenliste.pop(i))
                self.geladenes_gewicht = self.geladenes_gewicht + p.gewicht
                p.set_aufzug_x(aufzugpos=self.x_real, aufzugbreite=self.breite)
            # ohne Kapazitätsgrenze:
            """if p.wartet :
                self.personenliste.append(stockwerk.personenliste.pop(i))
                p.wartet = False # remove?
            """

        if self.aufwaerts:
            return (False, True) # Aufwärtssignal löschen
        else:
            return (True, False) # Abwärtssignal löschen

    # Die Personen, die am Zielstockwerk angekommen sind, steigen aus:
    def personenrauslassen(self, stockwerk):
        for i, p in enumerate(self.personenliste):
            if p.zielstockwerk == stockwerk.index:
                p.set_x(aufzugpos=self.x_real, aufzugbreite=self.breite)
                p.despawn_normal()
                self.geladenes_gewicht = self.geladenes_gewicht - p.gewicht
                stockwerk.personenliste.append(self.personenliste.pop(i))

    # Aufzug mit h = h + v bewegen. [h]=meter, [v]=meter/s, h-Achse nach oben, un die View wird umgeformt auf den Startpunkt (0,0) oben-links im canvas.
    def move(self):
        if self.aufwaerts:
            if self.y_pos + self.geschwindigkeit_modifiziert > self.zielstockwerk * STOCKWERKHOEHE:
                self.y_pos = self.zielstockwerk * STOCKWERKHOEHE
            else:
                self.y_pos = min(self.y_pos + self.geschwindigkeit_modifiziert, (STOCKWERKE-1) * STOCKWERKHOEHE)
            if self.y_pos + self.geschwindigkeit_modifiziert > (STOCKWERKE-1) * STOCKWERKHOEHE:
                self.aufwaerts = False
        else:
            if self.y_pos - self.geschwindigkeit_modifiziert < self.zielstockwerk * STOCKWERKHOEHE:
                self.y_pos = self.zielstockwerk * STOCKWERKHOEHE
            else:
                self.y_pos = max(self.y_pos - self.geschwindigkeit_modifiziert, 0)
            if self.y_pos - self.geschwindigkeit_modifiziert < 0:
                self.aufwaerts = True
        pass
    
    # Der Aufzug dockt von einem Stockwerk ab:
    def exitFloor(self, index: int, stockwerk):
        self.stockwerk = None
        return stockwerk.aufzugliste.pop(index)

    # Der Aufzug dockt an ein Stockwerk an:
    def enterTargetFloor(self, index, freieAufzugsliste: list, stockwerkliste: list):
        #print(self.stockwerk, self.zielstockwerk, stockwerkliste[self.zielstockwerk].index, self.y_pos, stockwerkliste[self.zielstockwerk].index* STOCKWERKHOEHE)
        self.stockwerk = self.zielstockwerk
        self.y_pos = stockwerkliste[self.zielstockwerk].index * STOCKWERKHOEHE
        stockwerkliste[self.zielstockwerk].aufzugliste.append(freieAufzugsliste.pop(index))
        """self.stockwerk = None
        return stockwerk.aufzugliste.pop(index)"""

    # Neues Zielstockwerk auswählen (für angedockte Aufzüge, die beladen wurden und die Tür geschlossen haben):
    def chooseTarget(self, startstockwerk: int, stockwerkliste):
        
        #Zufälliges Stockwerk:
        if self.strategie == 'random':
            self.zielstockwerk = random.choice([i for i in stockwerkliste if i != startstockwerk])
        
        #Alle Stockwerke nachbarweise anfahren:
        if self.strategie == 'alle':
            """if startstockwerk == stockwerkliste[0]:
                self.aufwaerts = True
            if startstockwerk == stockwerkliste[-1]:
                self.aufwaerts = False"""
            if self.aufwaerts and startstockwerk < stockwerkliste[-1]:
                self.zielstockwerk = startstockwerk + 1
            if not self.aufwaerts and startstockwerk > stockwerkliste[0]:
                self.zielstockwerk = startstockwerk - 1
        
        #Die Passagiere stimmen üpber das Ziel ab, falls es keine Passagiere gibt, fährt der Aufzug zum nächstdringlichen Stockwerk
        if self.strategie == 'demokratisch':
            votes = [p.zielstockwerk for p in self.personenliste]
            # https://stackoverflow.com/questions/1518522/find-the-most-common-element-in-a-list
            if len(self.personenliste) > 0:
                self.zielstockwerk = mode(votes)
            else:
                # Bestimme Ziel aus der Prui
                self.zielstockwerk = self.ai.get_first()
            #print(votes, self.zielstockwerk)
            #c = Counter(votes)
            #c1 = c.most_common(1)
            #print(c1)
            #self.zielstockwerk = 3

        if self.strategie == 'kommuniziert':
            votes = [p.zielstockwerk for p in self.personenliste]
            # https://stackoverflow.com/questions/1518522/find-the-most-common-element-in-a-list
            #print(votes)
            if len(self.personenliste) > 0:
                self.zielstockwerk = mode(votes)
            else:
                self.zielstockwerk = ai.get_first()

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

    def set_x(self, links_x_pos: float):
        self.x_real = links_x_pos+self.breite/2

    def to_string(self):
        return "Aufzugsposition: x:"+str(self.x_rang)+" y:"+str(self.y_pos)

    def modify_speed(self, slidervalue):
        self.geschwindigkeit_modifiziert = self.geschwindigkeit_start * slidervalue
        self.tuergeschwindigkeit_modifiziert = self.tuergeschwindigkeit_start * slidervalue

    def only_VIP(self) -> bool:
        return False

class kleinerAufzug(Aufzug):
    def __init__(self, ai, index=0, stockwerk=0) -> None:
        super().__init__(ai, index, stockwerk)
        self.gewichtskapazitaet = 1125 #kg
        self.personenkapazitaet = 15 #anzahl
        self.breite = 1.5 #meter
        self.geschwindigkeit_start = 1.0/FPS #meter/sec
        self.geschwindigkeit_modifiziert = 1.0/FPS #meter/sec
        self.tuer_breite = 0  # Initiale Türbreite (geschlossen)
        self.max_tuer_breite = self.breite / 2

class grosserAufzug(Aufzug):
    def __init__(self, ai, index=0, stockwerk=0) -> None:
        super().__init__(ai, index, stockwerk)
        self.gewichtskapazitaet = 2550 #kg
        self.personenkapazitaet = 34 #anzahl
        self.breite = 2.0 #meter
        self.geschwindigkeit_start = 0.63/FPS #meter/sec
        self.geschwindigkeit_modifiziert = 0.63/FPS #meter/sec
        self.tuer_breite = 0  # Initiale Türbreite (geschlossen)
        self.max_tuer_breite = self.breite / 2

class Penthouseaufzug(Aufzug):
    def __init__(self, ai, index=0, stockwerk=0) -> None:
        super().__init__(ai, index, stockwerk)
        self.gewichtskapazitaet = 500 #kg
        self.personenkapazitaet = 5 #anzahl
        self.breite = 1.3 #meter
        self.geschwindigkeit_start = 1.0/FPS #meter/sec
        self.geschwindigkeit_modifiziert = 1.0/FPS #meter/sec
        self.tuer_breite = 0  # Initiale Türbreite (geschlossen)
        self.max_tuer_breite = self.breite / 2
    
    def choosePenthouse(self):
        self.zielstockwerk = STOCKWERKE - 1

    def only_VIP(self) -> bool:
        only = True
        for p in self.personenliste:
            only = only and p.vip
        return only
    
    # Die Personen, die am Zielstockwerk angekommen sind, steigen aus:
    def personenrauslassen(self, stockwerk):
        for i, p in enumerate(self.personenliste):
            #print(p.zielstockwerk)
            if p.zielstockwerk == stockwerk.index:
                p.set_x(aufzugpos=self.x_real, aufzugbreite=self.breite)
                if p.vip:
                    p.despawn_vip()
                else:
                    p.despawn_normal()
                self.geladenes_gewicht = self.geladenes_gewicht - p.gewicht
                stockwerk.personenliste.append(self.personenliste.pop(i))
    
    # Versuche, alle wartenden Personen (mit VIP) aufzunehmen:
    def personenaufnehmen(self, stockwerk) -> (bool, bool):
        for i, p in enumerate(stockwerk.personenliste):
            # Personen aufnehmen, solange Kapazität nicht überschritten:
            if p.wartet and (self.geladenes_gewicht + p.gewicht <= self.gewichtskapazitaet) and (len(self.personenliste)+1 <= self.personenkapazitaet) :
                self.personenliste.append(stockwerk.personenliste.pop(i))
                self.geladenes_gewicht = self.geladenes_gewicht + p.gewicht
                p.set_aufzug_x(aufzugpos=self.x_real, aufzugbreite=self.breite)

    # Neues Zielstockwerk auswählen (für angedockte Aufzüge, die beladen wurden und die Tür geschlossen haben):
    def chooseTarget(self, startstockwerk: int, stockwerkliste):
        
        #Zufälliges Stockwerk:
        if self.strategie == 'random':
            self.zielstockwerk = random.choice([i for i in stockwerkliste if i != [startstockwerk, STOCKWERKE-1]])
        
        #Alle Stockwerke nachbarweise anfahren:
        if self.strategie == 'alle':
            if startstockwerk == stockwerkliste[0]:
                self.aufwaerts = True
            if startstockwerk == stockwerkliste[-1]:
                self.aufwaerts = False
            if self.aufwaerts and startstockwerk < stockwerkliste[-2]:
                self.zielstockwerk = startstockwerk + 1
            if not self.aufwaerts and startstockwerk > stockwerkliste[0]:
                self.zielstockwerk = startstockwerk - 1
        
        #Die Passagiere stimmen üpber das Ziel ab, falls es keine Passagiere gibt, fährt der Aufzug zum nächstdringlichen Stockwerk
        if self.only_VIP():
            votes = [p.zielstockwerk-1 for p in self.personenliste]
        else:
            votes = [p.zielstockwerk for p in self.personenliste if not p.vip ]
        
        if self.strategie == 'demokratisch':
            
            # https://stackoverflow.com/questions/1518522/find-the-most-common-element-in-a-list
            if len(self.personenliste) > 0:
                self.zielstockwerk = mode(votes)
            else:
                # Bestimme Ziel aus der Prioritätsliste
                self.zielstockwerk = self.ai.get_first()
            
        if self.strategie == 'kommuniziert':
            # https://stackoverflow.com/questions/1518522/find-the-most-common-element-in-a-list
            print(votes)
            if len(self.personenliste) > 0:
                self.zielstockwerk = mode(votes)
            else:
                self.zielstockwerk = ai.get_first()

        if self.stockwerk == STOCKWERKE-2 and self.only_VIP():
            self.choosePenthouse()

        # versus snap:
        #print(self.zielstockwerk, startstockwerk)
        if self.zielstockwerk < startstockwerk:
            self.aufwaerts = False
        if self.zielstockwerk > startstockwerk:
            self.aufwaerts = True

if __name__ == "__main__":
    ai = AufzuegeAI.AufzugAI(STOCKWERKE)
    A = Aufzug(ai)
    B = kleinerAufzug(ai)
    C = grosserAufzug(ai)
    print(A.gewichtskapazitaet, B.gewichtskapazitaet, C.gewichtskapazitaet)
    #print(A.to_string())