import turtle as t

t.Screen().bgcolor("Orange")

scr = t.Screen()
scr.setup(400,300)

t.title("Welcome to Turtle")

new_turtle = t.Turtle()

for i in range(4):
	new_turtle.forward(100)
	new_turtle.left(90)
	