
import turtle, random

t = turtle.Turtle()
t.speed(0)
turtle.bgcolor("black")

colors = ["red", "orange", "yellow", "green", "blue", "purple"]
a=0
while True:
    t.color(random.choice(colors))
    t.forward(random.randint(20, 100))
    t.right(random.randint(0, 360))
    t.forward(2)
    t.right(a)
    a += 1