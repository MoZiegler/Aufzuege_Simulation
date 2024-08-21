import pygame
import sys
import time

# Initialisierung von Pygame
pygame.init()

# Farben
WHITE = (255, 255, 255)
GRAY = (169, 169, 169)
BLUE = (0, 0, 255)
BLACK = (0, 0, 0)

# Bildschirmgröße
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Elevator Simulation with Persons")

# Stockwerkpositionen
FLOORS = [300, 200, 100, 0]

# Aufzugklasse
class Elevator:
    def __init__(self, x):
        self.x = x
        self.y = FLOORS[0]
        self.width = 50
        self.height = 50
        self.color = GRAY
        self.target_floor = 0

    def draw(self):
        pygame.draw.rect(screen, self.color, (self.x, self.y, self.width, self.height))

    def move(self):
        target_y = FLOORS[self.target_floor]
        if self.y < target_y:
            self.y += 2
        elif self.y > target_y:
            self.y -= 2

    def set_target(self, floor):
        self.target_floor = floor

# Personklasse
class Person:
    def __init__(self, floor, elevator, target_floor):
        self.floor = floor
        self.x = 550
        self.y = FLOORS[floor] + 25
        self.radius = 15
        self.color = BLUE
        self.elevator = elevator
        self.target_floor = target_floor
        self.in_elevator = False

    def draw(self):
        pygame.draw.circle(screen, self.color, (self.x, self.y), self.radius)

    def move_to_elevator(self):
        if self.x < self.elevator.x + 25:
            self.x += 2
        else:
            self.in_elevator = True

    def call_elevator(self):
        self.elevator.set_target(self.floor)

    def ride_elevator(self):
        if self.in_elevator and self.elevator.y == self.y - 25:
            self.elevator.set_target(self.target_floor)

# Initialisiere Aufzüge
elevator1 = Elevator(150)
elevator2 = Elevator(275)
elevator3 = Elevator(400)

# Initialisiere Personen
person1 = Person(0, elevator1, 2)
person2 = Person(1, elevator2, 3)
person3 = Person(2, elevator3, 0)

# Sequenz von Ereignissen
events = [
    (person1, 2),  # Person 1 ruft den Aufzug und möchte zu Stockwerk 2
    (person2, 3),  # Person 2 ruft den Aufzug und möchte zu Stockwerk 3
    (person3, 0),  # Person 3 ruft den Aufzug und möchte zu Stockwerk 0
]

# Spielschleife
clock = pygame.time.Clock()
start_time = time.time()
running = True

while running:
    screen.fill(WHITE)

    # Ereignisse verarbeiten
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Aufzüge und Personen bewegen
    elevator1.move()
    elevator2.move()
    elevator3.move()

    current_time = time.time()

    for person, target_floor in events:
        if current_time - start_time > 2 * events.index((person, target_floor)):
            person.call_elevator()
            if not person.in_elevator:
                person.move_to_elevator()
            else:
                person.ride_elevator()

    # Stockwerke zeichnen
    for floor in FLOORS:
        pygame.draw.line(screen, BLACK, (0, floor + 50), (WIDTH, floor + 50), 2)

    # Aufzüge und Personen zeichnen
    elevator1.draw()
    elevator2.draw()
    elevator3.draw()

    person1.draw()
    person2.draw()
    person3.draw()

    # Bildschirm aktualisieren
    pygame.display.flip()
    clock.tick(30)
