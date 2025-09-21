from turtle import Turtle, Screen
timmy1 = Turtle()
timmy1.shape("arrow")
timmy1.color("CadetBlue")
for _ in range(0, 3):
    for _ in range(0,3):
        timmy1.forward(40)
        timmy1.penup()
        timmy1.forward(40)
        timmy1.pendown()
    timmy1.right(120)
timmy1.hideturtle()

timmy2 = Turtle()
timmy2.shape("arrow")
timmy2.color("DeepPink")
timmy2.right(270)
for _ in range(0, 3):
    for _ in range(0,3):
        timmy2.forward(40)
        timmy2.penup()
        timmy2.forward(40)
        timmy2.pendown()
    timmy2.right(120)
timmy2.hideturtle()

timmy3 = Turtle()
timmy3.shape("arrow")
timmy3.color("burlywood")
timmy3.right(180)
for _ in range(0, 3):
    for _ in range(0,3):
        timmy3.forward(40)
        timmy3.penup()
        timmy3.forward(40)
        timmy3.pendown()
    timmy3.right(120)
timmy3.hideturtle()

timmy4 = Turtle()
timmy4.shape("arrow")
timmy4.color("DarkSeaGreen")
timmy4.right(90)
for _ in range(0, 3):
    for _ in range(0,3):
        timmy4.forward(40)
        timmy4.penup()
        timmy4.forward(40)
        timmy4.pendown()
    timmy4.right(120)
timmy4.hideturtle()

screen = Screen()
screen.exitonclick()
