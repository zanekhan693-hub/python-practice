
import turtle
import math

t = turtle.Turtle()
t.speed(3)

base = 120
height = 140
hypotenuse = math.sqrt(base**2 + height**2)

# Green triangle
t.color("green")
t.penup()
t.goto(0, -120)
t.setheading(0)
t.pendown()

t.forward(base)
t.left(90)
t.forward(height)
t.setheading(180 + math.degrees(math.atan(height/base)))
t.forward(hypotenuse)

# Red triangle
t.color("red")
t.penup()
t.goto(-15, -105)
t.setheading(0)
t.pendown()

t.forward(base)
t.left(90)
t.forward(height)
t.setheading(180 + math.degrees(math.atan(height/base)))
t.forward(hypotenuse)

# Yellow triangle
t.color("gold")
t.penup()
t.goto(-30, -90)
t.setheading(0)
t.pendown()

t.forward(base)
t.left(90)
t.forward(height)
t.setheading(180 + math.degrees(math.atan(height/base)))
t.forward(hypotenuse)

# Purple triangle
t.color("purple")
t.penup()
t.goto(-45, -75)
t.setheading(0)
t.pendown()

t.forward(base)
t.left(90)
t.forward(height)
t.setheading(180 + math.degrees(math.atan(height/base)))
t.forward(hypotenuse)

turtle.done()
