from turtle import Turtle, Screen
from random import randint

screen = Screen()
turs = []
winning_color = ''
y = [190, 115, 40, -40, -115, -190]
col = ["red", "orange", "yellow", "lightgreen", "teal", "purple"]

for tur_index in range(0, 6):
    new_tur= Turtle("turtle")
    new_tur.shapesize(2)
    new_tur.color(col[tur_index])
    new_tur.penup()
    new_tur.goto(x = -610, y = y[tur_index])
    turs.append(new_tur)
    tur_index += 1

bet = screen.textinput("Place your bet", "Which color do you think will win - red, orange, yellow, lightgreen, teal or purple?")
race = True

while race:
    for i in range(0, 6):
        turs[i].forward(randint(0, 10))
        if turs[i].xcor() > 585:
            race = False
        i += 1
print("The participating turtle are:")
for i in range(0, 6):
    turs[i] = col[i]
    print(turs[i])
    i += 0
    winning_color = turs[i]
    i += 1

if winning_color == bet:
    print(f"You've won! The {winning_color} turtle is the winner!")
else:
    print(f"You've lost! The {winning_color} turtle is the winner!")
screen.setup(580,600)
screen.exitonclick()
''''''