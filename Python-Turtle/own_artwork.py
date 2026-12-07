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

k = turtle.Turtle()
k.shape('turtle')

k.pencolor('blue')
k.fillcolor('blue')

for i in range(6):
    if i % 2 == 0:
        k.pencolor('blue')
        k.fillcolor('blue')
    else:
        k.pencolor('light blue')
        k.fillcolor('light blue')
    
    k.begin_fill()
    
    k.setheading(0 + 60 * i)
    k.forward(120)
    k.left(45)
    k.forward(90)
    k.left(90)
    k.forward(90)
    k.goto(0, 0)
    
    k.end_fill()

k.penup()
