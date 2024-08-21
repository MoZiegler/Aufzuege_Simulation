import Stockwerke
import Aufzuege
import Personen

class Controller():
    def __init__(self) -> None:
        self.Stockwerke = []
        for i in range(6):
            s = Stockwerke.Stockwerk(i)
            s.spawnAufzug()
            self.Stockwerke.append(s)

    def one_sec_loop():
            while False:
                continue
            pass
    
if __name__ == "__main__":
    c = Controller()
    c.one_sec_loop()