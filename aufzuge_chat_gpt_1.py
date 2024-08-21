import tkinter as tk

class Elevator:
    def __init__(self, canvas, x, floors):
        self.canvas = canvas
        self.x = x
        self.y = floors[0]
        self.floors = floors
        self.elevator_rect = canvas.create_rectangle(x, self.y, x+50, self.y+50, fill="gray")
    
    def move_to_floor(self, floor):
        target_y = self.floors[floor]
        self.canvas.move(self.elevator_rect, 0, target_y - self.y)
        self.y = target_y

def create_floors():
    floor_positions = {}
    for i in range(4):
        floor_positions[i] = 300 - i * 100
    return floor_positions

def move_elevator1():
    elevator1.move_to_floor(int(floor_var1.get()))

def move_elevator2():
    elevator2.move_to_floor(int(floor_var2.get()))

def move_elevator3():
    elevator3.move_to_floor(int(floor_var3.get()))

root = tk.Tk()
root.title("Elevator Simulation")

canvas = tk.Canvas(root, width=300, height=400)
canvas.pack()

# Draw floors
floor_positions = create_floors()
for i in range(4):
    canvas.create_line(0, floor_positions[i], 300, floor_positions[i], fill="black")
    canvas.create_text(10, floor_positions[i] - 10, text=f"Floor {i}")

# Create elevators
elevator1 = Elevator(canvas, 50, floor_positions)
elevator2 = Elevator(canvas, 125, floor_positions)
elevator3 = Elevator(canvas, 200, floor_positions)

# Control panels
frame = tk.Frame(root)
frame.pack()

tk.Label(frame, text="Elevator 1").grid(row=0, column=0)
floor_var1 = tk.StringVar(value="0")
tk.OptionMenu(frame, floor_var1, "0", "1", "2", "3").grid(row=0, column=1)
tk.Button(frame, text="Move", command=move_elevator1).grid(row=0, column=2)

tk.Label(frame, text="Elevator 2").grid(row=1, column=0)
floor_var2 = tk.StringVar(value="0")
tk.OptionMenu(frame, floor_var2, "0", "1", "2", "3").grid(row=1, column=1)
tk.Button(frame, text="Move", command=move_elevator2).grid(row=1, column=2)

tk.Label(frame, text="Elevator 3").grid(row=2, column=0)
floor_var3 = tk.StringVar(value="0")
tk.OptionMenu(frame, floor_var3, "0", "1", "2", "3").grid(row=2, column=1)
tk.Button(frame, text="Move", command=move_elevator3).grid(row=2, column=2)

root.mainloop()
