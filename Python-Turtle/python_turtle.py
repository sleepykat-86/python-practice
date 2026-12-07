import turtle

# Create the screen (the window the turtle draws in). Do not modify.
screen = turtle.Screen() 


# --- Setup code. Do not modify. ---
# Turtle draws inside a regular window. The two following lines
# find that window and make it stay on top of Thonny, so you can
# watch your drawing without it hiding behind other windows.
root = screen.getcanvas().winfo_toplevel()   # get the turtle window
root.attributes("-topmost", True)            # keep it in front
# --- End of setup code ---

# --- Enter your code here ---

franklin = turtle.Turtle()

print(f'franklin\'s speed: {franklin.speed()}.')
franklin.speed(3)
print(f'franklin\'s speed: {franklin.speed()}.')
print(f'franklin\'s position: {franklin.pos()}.')
print(f'franklin\'s fill color: {franklin.fillcolor()}.')
print(f'franklin\'s pen size: {franklin.pensize()}.')
franklin.shape('turtle')
franklin.fillcolor('red')
franklin.pencolor('red')
franklin.pensize(2)


#first triangle
franklin.begin_fill()

franklin.forward(200)
franklin.left(90)
franklin.forward(200)
franklin.left(135)
franklin.forward(282.84)

franklin.end_fill()


#go to start position
franklin.penup()
franklin.goto(-60, 60)
franklin.setheading(0) #turns franklin east
franklin.pendown()

#second triangle
franklin.begin_fill()

franklin.forward(200)
franklin.left(90)
franklin.forward(200)
franklin.left(135)
franklin.forward(282.84)

franklin.end_fill()

