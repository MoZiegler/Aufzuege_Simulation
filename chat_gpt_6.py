import pygame
import random
import sys
 
# Initialisierung von Pygame
pygame.init()

# Farben
WHITE = (255, 255, 255)
GRAY = (169, 169, 169)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)
RED = (255, 0, 0)

# Bildschirmgröße
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Elevator Simulation")

# Stockwerkpositionen
FLOORS = [300, 200, 100, 0]

# Aufzugklasse
class Elevator:
    def __init__(self, x):
        widths = [50,60,70,]
        self.x = x
        self.y = FLOORS[0]
        self.width = random.choice(widths)
        self.height = 50
        self.color = GRAY
        self.door_width = 0  # Initiale Türbreite (geschlossen)
        self.max_door_width = self.width // 2
        self.door_opening = False
        self.door_closing = False
        self.speed = max(1, 5 - self.width // 16)  # Breitere Aufzüge sind langsamer
        self.door_speed = max(1, 5 - self.width // 20)  # Breitere Aufzüge haben langsamer öffnende Türen
        self.target_floor = random.choice([0, 1, 2, 3])
        self.wait_time = 0  # Zeit, die der Aufzug an einem Stockwerk wartet
        self.moving = True

    def draw(self):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))
        # Türen zeichnen
        pygame.draw.rect(screen, WHITE, (self.x, self.y, self.door_width, self.height))
        pygame.draw.rect(screen, WHITE, (self.x + self.width - self.door_width, self.y, self.door_width, self.height))

    def move(self):
        if self.moving:  # Bewegung nur, wenn der Aufzug nicht wartet
            if self.y < FLOORS[self.target_floor]:
                self.y += self.speed
            elif self.y > FLOORS[self.target_floor]:
                self.y -= self.speed
            else:
                self.moving = False
                self.door_opening = True
                self.wait_time = 80  # Wartezeit in Frames (~2 Sekunden)
        else:
            if self.wait_time > 0:
                self.wait_time -= 1
                if self.door_opening:
                    self.door_width += self.door_speed
                    if self.door_width >= self.max_door_width:
                        self.door_width = self.max_door_width
                        self.door_opening = False
                elif self.wait_time < 30 and not self.door_closing:
                    self.door_closing = True
                elif self.door_closing:
                    self.door_width -= self.door_speed
                    if self.door_width <= 0:
                        self.door_width = 0
                        self.door_closing = False
                        self.moving = True
                        self.target_floor = random.choice([i for i in range(4) if i != self.target_floor])

# Personklasse
class Person:
    def __init__(self, floor):
        self.floor = floor
        self.x = random.randint(20, 80)
        self.y = FLOORS[floor] + 25
        self.radius = 15
        self.color = BLUE
        self.waiting = True
        self.in_elevator = False
        self.exiting = False
        self.target_floor = random.choice([i for i in range(4) if i != floor])
        self.elevator = None  # Der Aufzug, den die Person nimmt

    def draw(self):
        if self.waiting or self.in_elevator or self.exiting:
            pygame.draw.circle(screen, self.color, (self.x, self.y), self.radius)

    def move_to_elevator(self, elevator):
        if self.waiting and elevator.y == self.y - 25 and elevator.wait_time > 0 and elevator.door_width == elevator.max_door_width:
            if self.x < elevator.x + elevator.width // 2:  # Bewegt sich in Richtung des Aufzugs
                self.x += 5  # Schrittweise Bewegung nach rechts
            else:  # Person hat den Aufzug erreicht
                self.waiting = False
                self.in_elevator = True
                self.elevator = elevator
    
    def ride_elevator(self):
        if self.in_elevator and self.elevator:
            self.y = self.elevator.y + 25  # Synchronisiere die Y-Position mit dem Aufzug

    def exit_elevator(self):
        if self.in_elevator and self.elevator and self.elevator.y == FLOORS[self.target_floor] and self.elevator.wait_time > 0 and elevator.door_width == elevator.max_door_width:
            self.in_elevator = False
            self.exiting = True
            self.elevator = None
            

    def walk_out(self):
        if self.exiting:
            self.x += 2  # Bewege die Person nach rechts
            if self.x > WIDTH:  # Wenn die Person aus dem Bildschirm raus ist
                self.exiting = False

# Initialisiere Aufzüge
elevators = [Elevator(150), Elevator(275), Elevator(400)]

# Liste für Personen
persons = []

# Spielschleife
clock = pygame.time.Clock()
running = True

# Zufällig Personen erscheinen lassen
person_spawn_time = 0

while running:
    screen.fill(WHITE)

    # Ereignisse verarbeiten
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Aufzüge bewegen
    for elevator in elevators:
        elevator.move()

    # Personen erscheinen lassen
    if pygame.time.get_ticks() - person_spawn_time > 2000:  # Alle 2 Sekunden
        new_person = Person(random.choice(range(4)))
        persons.append(new_person)
        person_spawn_time = pygame.time.get_ticks()

    # Personen zeichnen und bewegen
    for person in persons:
        for elevator in elevators:
            person.move_to_elevator(elevator)
        person.ride_elevator()
        person.exit_elevator()
        person.walk_out()
        person.draw()

    # Stockwerke zeichnen
    for floor in FLOORS:
        pygame.draw.line(screen, BLACK, (0, floor + 50), (WIDTH, floor + 50), 2)

    # Aufzüge zeichnen
    for elevator in elevators:
        elevator.draw()

    # Bildschirm aktualisieren
    pygame.display.flip()
    clock.tick(30)
    