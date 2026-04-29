import turtle as t
import random
new_turtle = t.Turtle()
scr = t.Screen()
colors = ['red', 'purple', 'blue', 'green', 'orange', 'yellow'] 
scr.bgcolor('black') 
new_turtle.speed('fastest')
new_turtle.hideturtle()
while True:
  for i in range(200):
    new_turtle.pencolor(random.choice(colors))
    new_turtle.width(i/100 + 1)
    new_turtle.forward(i) 
    new_turtle.left(59)
    
  