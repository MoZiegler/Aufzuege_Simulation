import random
import time
import Statistik

class Person():
    def __init__(self, startstockwerk=0, stockwerke=2) -> None:
        self.startstockwerk = startstockwerk
        # random integer w/o startstockwerk: 
        # https://stackoverflow.com/questions/42999093/generate-random-number-in-range-excluding-some-numbers
        self.zielstockwerk = random.choice([i for i in range(stockwerke) if i not in [startstockwerk]])
        self.gewicht = random.gauss(mu=75, sigma=5.0)
        self.stehposition = random.uniform(a=0, b=3.0)
        self.startzeit = time.time()
        self.endzeit = None
        self.genervtzeit = self.startzeit + random.randint(10,20)
        self.spawn()
    
    def spawn(self, stat: Statistik.Statistik):
        pass

    def despawn_normal(self, stat: Statistik.Statistik):
        pass

    def despawn_genervt(self, stat: Statistik.Statistik):
        pass

    def aufzugrufknopf_druecken(self):
        pass

    def stockwerktaste_betaetigen(self):
        pass

if __name__ == "__main__":
    andre = Person(stockwerke=3)
    moritz = Person()
    print(andre.startzeit, andre.genervtzeit)
    print(type(andre.startzeit))
    print(andre.zielstockwerk)
    print(moritz.zielstockwerk)