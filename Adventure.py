import pyglet
from pyglet.shapes import Line
from pyglet.shapes import Rectangle
import math
import random
import time

ACTIONS = ["UP", "DOWN", "LEFT", "RIGHT"]

Q = {}

Shapes = []

State = (0,0)

alpha = 0.2 # How much new information overrides old information
gamma = 0.6 # How much the agent factors future rewards
epsilon = 1 # Probability of random action; will slowly reduce as agent improves

window = pyglet.window.Window(1200,600, "Adventure")

# Game Shapes

for i in range(5):
    Shapes.append(Line((i+1)*200,0,(i+1)*200,600,3,color = (255,255,255)))
for i in range(2):
    Shapes.append(Line(0,(i+1)*200,1200,(i+1)*200,3,color = (255,255,255)))

Shapes.append(Rectangle(200,0,200,400,color = (200,200,200)))
Shapes.append(Rectangle(600,200,200,400,color = (200,200,200)))

Shapes.append(Rectangle(1000,0,200,200,color = (200,0,0)))
Shapes.append(Rectangle(1000,400,200,200,color = (0,200,0)))

WALLS = [(1,0),(1,1),(-1,0),(3,2),(5,-1),
                 (0,-1),(-1,1),(-1,2),(0,3),(1,3),(3,1),(6,0),(6,2),
                (2,3),(2,-1),(3,-1),(4,-1),(4,3),(6,1)]

# Player

Origin = 25

image = pyglet.image.load("player.png")
image.get_texture().mag_filter = pyglet.gl.GL_NEAREST
image.get_texture().min_filter = pyglet.gl.GL_NEAREST
Player = pyglet.sprite.Sprite(image, x = Origin, y = Origin)
Player.scale = 5

# Q Learning 

def ReturnReward(State):
        # Goal Logic
    if (State == (5,2)):
        print(Q)
        return 100
    elif (State == (5,0)):
        return -20
    else:
        return -0.1
    

def ReturnQValue(State, Action):
    return Q.get((State,Action),0.0)

def UpdateQValue(State, Action, Reward, NextState):
    CurrentQValue = ReturnQValue(State, Action)

    Best_Next = max(ReturnQValue(NextState,a) for a in ACTIONS)
    NewQValue = CurrentQValue + alpha * (Reward + gamma * Best_Next - CurrentQValue)

    Q[(State,Action)] = NewQValue

def ReturnAction(State):
    if random.random() < epsilon:
        return random.choice(ACTIONS)

    # Action equals the action of the higest Q Value
    Action = max(ACTIONS,key=lambda a: ReturnQValue(State, a))

    return Action

def TakeAction(State,Action):

    Prev_State = State
    
    if Action == "UP":
        State = (State[0], State[1]+1)
    elif Action == "DOWN":
        State = (State[0], State[1]-1)
    elif Action == "LEFT":
        State = (State[0]-1, State[1])
    elif Action == "RIGHT":
        State = (State[0]+1, State[1])

    # Wall Logic
    if State in WALLS:
        return Prev_State

    return State
        
def GameUpdate(dt):
    global State
    Reward = 0

    # Player Position Logic - 

    Player.x = State[0] * 200 + Origin
    Player.y = State[1] * 200 + Origin

    # State Action Reward State Action Reward...

    Action = ReturnAction(State)

    NextState = TakeAction(State,Action)
    
    Reward = ReturnReward(NextState)

    UpdateQValue(State, Action, Reward, NextState)

    if NextState == (5,2) or NextState == (5,0):
        State = (0,0)
    else:
        State = NextState

    global epsilon
    epsilon = max(0.01, epsilon - 0.001) # Less random over time
    
@window.event
def on_draw():
    window.clear()
    
    for i in range(len(Shapes)):
        Shapes[i].draw()
    Player.draw()

pyglet.clock.schedule_interval(GameUpdate,0.1)
pyglet.app.run()
