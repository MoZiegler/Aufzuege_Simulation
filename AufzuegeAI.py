class AufzugAI():
    def __init__(self, stockwerke) -> None:
        # Prioritäten, in welcher Reihenfolde Stockwerke angefahren werden sollen; key: Stockwerk, value: Dringlichkeit:
        self.prioritaetsdict = {k:0 for k in range(stockwerke)}
        pass
    
    # Wenn Ein Aufzug im Stockwerk ankommt, wird die Priorität des Stockwerks zurückgesetzt:
    def clearFloor(self, stockwerkindex) -> None:
        self.prioritaetsdict[stockwerkindex] = 0
        return
    
    # Wenn eine Person auf den Aufzugrufschalter drückt, wird die Priorität des Stockwerks erhöht:
    def increaseFloor(self, stockwerkindex) -> None:
        self.prioritaetsdict[stockwerkindex] = self.prioritaetsdict[stockwerkindex] + 1
        return

    # Das Stockwerk mit der höchsten Priorität:
    def get_first(self) -> int:
        return max(self.prioritaetsdict, key=self.prioritaetsdict.get)

class KommunizierteAufzugAI(AufzugAI):
    def __init__(self, stockwerke) -> None:
        super().__init__(stockwerke)
        # Welche Stockwerke sind in Zukunft noch anzufahren? Für die Kommunikation zwischen Aufzügen.
        self.todo_floors = [i for i in range(stockwerke)]
        pass
        
    # Alle Stockwerke sollen wieder angefahren werden:
    def refresh_all_todos(self):
        self.todo_floors = [i for i in range(stockwerke)]
        return
    
    # Ein Aufzug reserviert das dringlichste Stockwerk:
    def assign_todo(self) -> int:
        key = self.get_first()
        index = self.todo_floors.index(key)
        return self.todo_floors.pop(index)

    # Reservierung wird freigegeben:
    def refresh_todo(self, stockwerkindex):
        self.todo_floors.append(stockwerkindex)
        self.todo_floors = list(set(self.todo_floors))

if __name__ == "__main__":
    ai = AufzugAI(3)
    ai.increaseFloor(2)
    ai.increaseFloor(2)
    ai.increaseFloor(1)
    ai.increaseFloor(0)
    print(ai.prioritaetsdict)
    ai.clearFloor(0)
    print(ai.prioritaetsdict)
    print(ai.get_first())