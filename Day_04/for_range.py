import turtle
import turtle as t
import random

def drunken_move():
    t.setheading(random.randint(0,360))
    t.forward(random.randint(100,200))
    t.stamp()

turtle.shape('turtle')
while(True):
    drunken_move()