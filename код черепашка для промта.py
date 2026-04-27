import turtle
import math

screen = turtle.Screen()
screen.setup(600, 600)
screen.bgcolor("black")

t = turtle.Turtle()
t.speed(8)
t.pensize(3)

def draw_spiral_right(x, y, size, color_name):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color(color_name)
    for angle in range(0, 360, 15):
        rad = math.radians(angle)
        r = size * (1 - angle / 720)
        dx = r * math.sin(rad)
        dy = r * math.cos(rad)
        t.goto(x + dx, y + dy)

def draw_spiral_left_with_break(x, y, size, color_name):
    t.penup()
    t.goto(x, y)
    t.pendown()
    t.color(color_name)
    for angle in range(0, -360, -15):
        rad = math.radians(angle)
        r = size * (1 + angle / 720)
        dx = r * math.sin(rad)
        dy = r * math.cos(rad)
        if angle == -180:
            t.penup()
            t.goto(x + dx, y + dy)
            t.pendown()
        else:
            t.goto(x + dx, y + dy)

def draw_frame():
    t.penup()
    t.goto(-200, -200)
    t.pendown()
    t.color("white")
    t.pensize(2)
    for _ in range(4):
        t.forward(400)
        t.left(90)

draw_frame()

draw_spiral_right(-120, 100, 60, "darkred")
draw_spiral_right(80, 100, 60, "darkred")
draw_spiral_right(-120, -80, 60, "darkred")
draw_spiral_right(80, -80, 60, "darkred")

draw_spiral_left_with_break(-20, 10, 60, "blue")

screen.exitonclick()
