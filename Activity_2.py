import turtle as t

t.Screen().bgcolor("Orange")
new_turtle = t.Turtle()
 
# first triangle 
new_turtle.forward(100) # draw base
 
new_turtle.left(120)
new_turtle.forward(100)
 
new_turtle.left(120)
new_turtle.forward(100)
 
new_turtle.penup()
new_turtle.right(150)
new_turtle.forward(50)
 
# second triangle 
new_turtle.pendown()
new_turtle.right(90)
new_turtle.forward(100)
 
new_turtle.right(120)
new_turtle.forward(100)
 
new_turtle.right(120)
new_turtle.forward(100)
 
