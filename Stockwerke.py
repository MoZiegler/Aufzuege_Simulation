import Aufzuege
import Personen
import Statistik
import AufzuegeAI

class Stockwerk():
    def __init__(self, ai: AufzuegeAI.AufzugAI, stat: Statistik.Statistik, index=0) -> None:
        self.index = index #index bzw. y postition 
        self.personenliste = [] 
        self.aufzugliste = []
        self.name = str(index) # EG, 1, 2, ...
        self.stat = stat
        self.ai = ai

    def selbstspawn(self):
        pass

    def spawnPerson(self, stockwerkezahl)-> Personen.Person:
        p = Personen.Person(ai=self.ai, stat=self.stat, startstockwerk=self.index, stockwerkezahl=stockwerkezahl)
        self.personenliste.append(p)
        return p

    def spawnAufzug(self, x_rang, stockwerkindex) -> Aufzuege.Aufzug:
        a = Aufzuege.Aufzug(ai=self.ai, index=x_rang, stockwerk=stockwerkindex)
        self.aufzugliste.append(a)
        return a
    
    def spawnKleinerAufzug(self, x_rang, stockwerkindex) -> Aufzuege.kleinerAufzug:
        a = Aufzuege.kleinerAufzug(ai=self.ai, index=x_rang, stockwerk=stockwerkindex)
        self.aufzugliste.append(a)
        return a
    
    def spawnGrosserAufzug(self, x_rang, stockwerkindex) -> Aufzuege.grosserAufzug:
        a = Aufzuege.grosserAufzug(ai=self.ai, index=x_rang, stockwerk=stockwerkindex)
        self.aufzugliste.append(a)
        return a
    
    def set_name(self, name: str):
        self.name = name
    
    #Überladen
    def to_string(self):
        return "Stockwerkindex: "+str(self.index)+", Aufzugliste: "+str(self.aufzugliste)+", Personenliste: "+str(self.personenliste)

class Funktionalstockwerk(Stockwerk):
    def __init__(self, ai: AufzuegeAI.AufzugAI, stat: Statistik.Statistik, index=0) -> None:
        super().__init__(ai, stat, index)

    def spawnPenthouseAufzug(self, x_rang, stockwerkindex) -> Aufzuege.Penthouseaufzug:
        a = Aufzuege.Penthouseaufzug(ai=self.ai, index=x_rang, stockwerk=stockwerkindex)
        self.aufzugliste.append(a)
        return a
    
    def spawnBunkerAufzug(self, x_rang, stockwerkindex) -> Aufzuege.Penthouseaufzug:
        a = Aufzuege.Penthouseaufzug(ai=self.ai, index=x_rang, stockwerk=stockwerkindex)
        self.aufzugliste.append(a)
        return a
    
    def spawnVIP(self, stockwerkezahl)-> Personen.Person:
        p = Personen.VIP(ai=self.ai, stat=self.stat, startstockwerk=self.index, stockwerkezahl=stockwerkezahl)
        self.personenliste.append(p)
        return p

if __name__ == "__main__":
    stat = Statistik.Statistik()
    ai = AufzuegeAI.AufzugAI
    s = Stockwerk(ai, stat)
    print(s.to_string())
