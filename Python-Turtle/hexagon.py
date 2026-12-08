import turtle

t = turtle.Turtle()
t.speed(3)

t.penup()
t.goto(0, 100)
t.setheading(330)
t.pendown()

for i in range(6):
    t.forward(100)
    t.right(60)

turtle.done()