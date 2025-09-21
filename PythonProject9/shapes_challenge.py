from turtle import Turtle, Screen
from random import *
timmy = Turtle()
timmy.color("cyan")
screen = Screen()
screen.colormode(255)

def draw():
    side = 3
    for _ in range(0, 7):
        for _ in range(0, side):
            angle = 360 / side
            timmy.forward(100)
            timmy.right(angle)
        r = randint(0,255)
        g = randint(0, 255)
        b = randint(0, 255)
        timmy.pencolor(r, g, b)
        side += 1

draw()
screen.exitonclick()
