from turtle import Turtle, Screen
from random import randint

screen = Screen()
screen.setup(580,600)
turs = []
winner_color = ''
y = [190, 115, 40, -40, -115, -190]
col = ["red", "orange", "yellow", "lightgreen", "teal", "purple"]

for tur_index in range(0, 6):
    new_tur= Turtle("turtle")
    new_tur.shapesize(2)
    new_tur.color(col[tur_index])
    new_tur.penup()
    new_tur.goto(x = -610, y = y[tur_index])
    turs.append(new_tur)

bet = screen.textinput("Place your bet", "Which color do you think will win - red, orange, yellow, lightgreen, teal or purple?")
race = True

while race:
    for i in range(0, 6):
        turs[i].forward(randint(0, 10))
        if turs[i].xcor() > 585:
            winner_color = turtle.pencolor()
            race = False
            break

print("The participating turtles are:")
for i in col:
    print(i)

if winning_color == bet:
    print(f"You've won! The {winner_color} turtle is the winner!")
else:
    print(f"You've lost! The {winner_color} turtle is the winner!")

screen.exitonclick()
