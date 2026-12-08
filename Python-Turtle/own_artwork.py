
import turtle

t = turtle.Turtle()
t.speed(3)

# Draw the house
t.color("blue")
for i in range(4):
    t.forward(100)
    t.left(90)

# Draw the roof
t.color("red")
t.left(45)
t.forward(71)
t.left(90)
t.forward(71)

turtle.done()
