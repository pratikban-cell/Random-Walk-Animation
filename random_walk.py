
import turtle, random

t = turtle.Turtle()
t.speed(100)
turtle.bgcolor("black")

colors = ["red", "orange", "yellow", "green", "blue", "purple"]
a=0
b=0
while True:
    t.color(random.choice(colors))
    t.forward(b)
    t.right(a)
    a += 2
    b += 2