import math

class Statistik():
    def __init__(self) -> None:
        self.gesamtpersonen = 0 #aggregate by Person.spawn()
        self.befoerdertepersonen = 0 #aggregate by Person.despawn_normal() 
        self.genervtepersonen = 0 #aggregate by Person.despawn_genervt()
        self.befoerderungsdauer = []

    def increment_gesamt(self):
        self.gesamtpersonen += 1

    def increment_befoerdert(self):
        self.befoerdertepersonen += 1

    def increment_genervt(self):
        self.genervtepersonen += 1

    def append_dauer(self, time):
        self.befoerderungsdauer.append(time)

    def get_befoerderungsdauer_mean(self):
        return sum(self.befoerderungsdauer)/len(self.befoerderungsdauer)
    
if __name__ == "__main__":
    s = Statistik()
    s.increment_gesamt()
    s.increment_gesamt()
    s.increment_gesamt()
    
    s.increment_genervt()
    s.increment_befoerdert()
    s.append_dauer(0.1)
    s.increment_befoerdert()
    s.append_dauer(0.3)

    print(s.gesamtpersonen)
    print(s.befoerdertepersonen)
    print(s.genervtepersonen)
    print(s.get_befoerderungsdauer_mean())