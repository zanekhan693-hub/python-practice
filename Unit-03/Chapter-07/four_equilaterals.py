import turtle

t = turtle.Turtle()
t.speed(3)

for i in range(4):
    size = 60 + (i * 30)

    for j in range(3):
        t.forward(size)
        t.left(120)

turtle.done()
