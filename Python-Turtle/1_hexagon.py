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

f = turtle.Turtle()
f.shape('turtle')
f.speed(2)

f.penup()
f.left(90)
f.forward(150)
f.left(90)
f.pendown()

f.left(30)
for i in range(6):
    f.forward(150)
    f.left(60)

# better solution
#
#for i in range(6):
#    f.forward(200)
#    f.left(60)
