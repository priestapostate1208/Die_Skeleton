
import turtle

# Set up turtle
tim = turtle.Turtle()
screen = turtle.Screen()
screen.tracer(0)

side_length = 150
origin_x = 0
origin_y = 300
trap_length = side_length / 5
checkerboard_rows_and_columns = 5
n = 5

tim.speed(0)


# Draw a square
def square(t, side):
    for _ in range(4):
        t.forward(side)
        t.right(90)


# Draw a trapezoid tab
def cubeTab(t, sz, L):
    t.forward(sz)
    t.left(120)
    t.forward(L)
    t.left(60)
    t.forward(sz - L)
    t.left(60)
    t.forward(L)
    t.left(120)


# Draw the decorative squares inside the B shape
def B_square_decoration(t, sz, n):
    x, y = t.pos()
    heading = t.heading()

    for _ in range(n):
        for _ in range(n):
            for _ in range(4):
                for _ in range(4):
                    square(t, sz / 4)
                    t.forward(sz / 4)
                t.right(90)
            t.forward(sz)

        t.penup()
        t.back(sz * n)
        t.right(90)
        t.forward(sz)
        t.left(90)
        t.pendown()

    t.goto(x, y)
    t.setheading(heading)


# Draw a B shape with tabs
def B_with_tabs(t, sz, L):
    t.left(90)
    cubeTab(t, sz, L)
    t.forward(sz)
    t.right(90)
    square(t, sz)
    B_square_decoration(t, sz / n, n)
    t.forward(sz)
    t.right(90)
    cubeTab(t, sz, L)


# Draw C-A-C shapes with tabs
def C_A_C_with_tabs(t, sz, L):
    t.fillcolor("yellow")
    t.begin_fill()
    t.end_fill()

    square(t, sz)
    cubeTab(t, sz, L)

    t.penup()
    t.forward(sz)
    t.right(90)
    t.forward(sz)
    t.pendown()

    square(t, sz)
    checkerboard(t, sz, checkerboard_rows_and_columns)

    t.penup()
    t.forward(2 * sz)
    t.right(90)
    t.pendown()

    square(t, sz)
    cubeTab(t, sz, L)


# Draw a checkerboard
def checkerboard(t, sz, n):
    x, y = t.pos()
    cell = sz / n

    for i in range(n):
        for j in range(n):
            t.fillcolor("yellow" if (i + j) % 2 == 0 else "blue")
            t.begin_fill()
            square(t, cell)
            t.end_fill()
            t.forward(cell)

        y -= cell
        t.penup()
        t.goto(x, y)
        t.pendown()

    t.goto(x, y + sz)


# ---------------- MAIN PROGRAM ----------------

tim.penup()
tim.goto(origin_x, origin_y)
tim.pendown()

# Top square and tab
square(tim, side_length)
cubeTab(tim, side_length, trap_length)

# Top checkerboard
checkerboard(tim, side_length, checkerboard_rows_and_columns)

# First B shape
x = origin_x
y = origin_y - 2 * side_length

tim.penup()
tim.goto(x, y)
tim.pendown()

B_with_tabs(tim, side_length, trap_length)

# C-A-C shapes
x -= side_length
y -= side_length

tim.penup()
tim.goto(x, y)
tim.left(180)
tim.pendown()

C_A_C_with_tabs(tim, side_length, trap_length)

# Second B shape
tim.penup()
tim.right(90)
tim.forward(2 * side_length)
tim.left(90)
tim.forward(2 * side_length)
tim.left(90)
tim.pendown()

B_with_tabs(tim, side_length, trap_length)

tim.penup()
tim.goto(x, y)

# Display final drawing
screen.update()
turtle.done()
