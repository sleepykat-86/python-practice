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

for i in range(0, 100, 25):
    for tri in range(3):
        f.forward(100 + i)
        f.left(120)


# better solution:

#side_length = 90
#for i in range(4):
#    for j in range(3):
#        f.forward(side_length)
#        f.left(120)
#    side_length += 10
