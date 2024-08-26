import Aufzuege
import Personen
import Statistik

class Stockwerk():
    def __init__(self, stat: Statistik.Statistik, index=0) -> None:
        self.index = index #index bzw. y postition 
        self.personenliste = [] 
        self.aufzugliste = []
        self.name = str(index) # EG, 1, 2, ...
        self.stat = stat

    def selbstspawn(self):
        pass

    def spawnPerson(self, stockwerkezahl)-> Personen.Person:
        p = Personen.Person(stat=self.stat, startstockwerk=self.index, stockwerkezahl=stockwerkezahl)
        self.personenliste.append(p)
        return p

    def spawnAufzug(self, x_rang, stockwerkindex) -> Aufzuege.Aufzug:
        a = Aufzuege.Aufzug(x_rang, stockwerkindex)
        self.aufzugliste.append(a)
        return a
    
    def spawnKleinerAufzug(self, x_rang, stockwerkindex) -> Aufzuege.kleinerAufzug:
        a = Aufzuege.kleinerAufzug(x_rang, stockwerkindex)
        self.aufzugliste.append(a)
        return a
    
    def spawnGrosserAufzug(self, x_rang, stockwerkindex) -> Aufzuege.grosserAufzug:
        a = Aufzuege.grosserAufzug(x_rang, stockwerkindex)
        self.aufzugliste.append(a)
        return a
    
    def set_name(self, name: str):
        self.name = name
    
    #Überladen
    def to_string(self):
        return "Stockwerkindex: "+str(self.index)+", Aufzugliste: "+str(self.aufzugliste)+", Personenliste: "+str(self.personenliste)
    
if __name__ == "__main__":
    stat = Statistik.Statistik()
    s = Stockwerk(stat)
    print(s.to_string())
