import turtle
import json
import os

# File to store pet state
STATE_FILE = "pet_state.json"

# Load pet state from file or initialize default values
def load_pet_state():
    if os.path.exists(STATE_FILE):
        with open(STATE_FILE, "r") as f:
            return json.load(f)
    else:
        return {"hunger": 50, "happiness": 50, "energy": 50}

# Save pet state to file
def save_pet_state():
    with open(STATE_FILE, "w") as f:
        json.dump({"hunger": hunger, "happiness": happiness, "energy": energy}, f)

# Initialize screen
screen = turtle.Screen()
screen.title("Virtual Turtle Simulator")
screen.bgcolor("lightblue")
screen.setup(width=600, height=600)

# Create pet turtle
pet = turtle.Turtle()
pet.shape("turtle")
pet.color("green")
pet.penup()
pet.goto(0, 0)

# Create status writer turtle
status_writer = turtle.Turtle()
status_writer.hideturtle()
status_writer.penup()
status_writer.goto(-250, 250)

# Create instruction writer turtle
instruction_writer = turtle.Turtle()
instruction_writer.hideturtle()
instruction_writer.penup()
instruction_writer.goto(-250, -250)
instruction_writer.write(
    "Controls:\n[F] Feed\n[P] Play\n[R] Rest",
    font=("Arial", 14, "italic")
)

# Load initial pet state
state = load_pet_state()
hunger = state["hunger"]
happiness = state["happiness"]
energy = state["energy"]

# Display pet stats
def display_stats():
    status_writer.clear()
    status_writer.write(
        f"Hunger: {hunger}\nHappiness: {happiness}\nEnergy: {energy}",
        font=("Arial", 16, "normal")
    )
    save_pet_state()

# Update pet stats periodically
def update_stats():
    global hunger, happiness, energy
    hunger = min(hunger + 5, 100)
    happiness = max(happiness - 2, 0)
    energy = max(energy - 3, 0)
    display_stats()
    screen.ontimer(update_stats, 5000)  # every 5 seconds

# Feed the pet
def feed():
    global hunger
    hunger = max(hunger - 20, 0)
    display_stats()

# Play with the pet
def play():
    global happiness, energy
    if energy >= 10:
        happiness = min(happiness + 20, 100)
        energy = max(energy - 10, 0)
    display_stats()

# Rest the pet
def rest():
    global energy
    energy = min(energy + 20, 100)
    display_stats()

# Bind keys to actions
screen.listen()
screen.onkey(feed, "f")
screen.onkey(play, "p")
screen.onkey(rest, "r")

# Start simulation
display_stats()
update_stats()
screen.mainloop()