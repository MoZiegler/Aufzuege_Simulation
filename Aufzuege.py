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
        self.breite = 2 #meter
        self.geschwindigkeit = 0.5 #meter/sec
        self.tuergeschwindigkeit= 0.5 #sec
        self.personenliste = []
        self.x_rang = index
        self.y_pos = 0
        self.stockwerk = stockwerk
        self.strategie = 'random'
        self.tuer_breite = 0  # Initiale Türbreite (geschlossen)
        self.max_tuer_breite = self.breite / 2

    #nachher mit strategie, hier random:
    def selfspawn(self):
        pass

    def closeDoor(self):
        pass

    def openDoor(self):
        pass

    def personenaufnehmen(self, person):
        pass

    def personenrauslassen(self, person):
        pass

    def move(self):
        pass

    # maybe:
    def checkFloor(self):
        pass

    # stop:
    def stop(self):
        pass

    def to_string(self):
        return "Aufzugsposition: x:"+str(self.x_rang)+" y:"+str(self.y_pos)


class kleinerAufzug(Aufzug):
    def __init__(self, index=0, stockwerk=0) -> None:
        super().__init__()
        self.gewichtskapazitaet = 1125 #kg
        self.personenkapazitaet = 15 #anzahl
        self.breite = 1.5 #meter
        self.geschwindigkeit = 1.0 #meter/sec

class grosserAufzug(Aufzug):
    def __init__(self, index=0, stockwerk=0) -> None:
        super().__init__()
        self.gewichtskapazitaet = 2550 #kg
        self.personenkapazitaet = 34 #anzahl
        self.breite = 2.0 #meter
        self.geschwindigkeit = 0.63 #meter/sec

if __name__ == "__main__":
    A = Aufzug()
    B = kleinerAufzug()
    C = grosserAufzug()
    print(A.gewichtskapazitaet, B.gewichtskapazitaet, C.gewichtskapazitaet)
    print(A.to_string())