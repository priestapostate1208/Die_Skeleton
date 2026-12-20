import turtle
tim = turtle.Turtle()
screen=turtle.Screen()
screen.tracer(0)
side_length=150
#side_length=150
origin_x= -0
origin_y= 300
trap_length=side_length/5
checkerboard_rows_and_columns=5
tim.speed(0)
n=4 #this is scalable



'''Creating a square with the turtle function, with a passed in variable  by the user. '''
def square(t,side):
    original_heading=t.heading()
    t.pendown()
    '''Draw one square of side length side with turtle t - then goes back to point of origin.'''
    for i in range(4):
        t.forward(side)
        t.right(90)
    t.setheading(original_heading)

def cubeTab(t,sz,L):
    '''This function creates a trapezoid of length sz, in height of L.'''
    t.pendown()
    t.forward(sz)
    t.left(120)
    t.forward(L)
    t.left(60)
    t.forward(sz-(2*(L/2)))
    t.left(60)
    t.forward(L)
    t.left(120)



def B_square_decoration(t,sz,n):
    b_sq_x,b_sq_y=t.pos()
    original_heading=t.heading()

    for c in range(n):
        for d in range(n):
            for e in range(4):
                for sq in range(4):
                    square(t,sz/4)
                    t.forward(sz/4)
                t.right(90)
            t.forward(sz)

        t.penup()
        t.back(sz*n)
        t.right(90)
        t.forward(sz)
        t.left(90)
        t.pendown()

    t.goto(b_sq_x,b_sq_y)
    t.setheading(original_heading)


def B_with_tabs(t,sz,L):
    '''This creates the "B" box, with tabs on either side.'''
    t.left(90)
    cubeTab(t,sz,L)
    t.forward(sz)
    t.right(90)
    square(t,sz)
    B_square_decoration(t,sz/n,n)
    t.forward(sz)
    t.right(90)
    cubeTab(t,sz,L)
        
def C_A_C_with_tabs(t,sz,L):
    '''This creates the "C" boxes, with an "A" box in between.'''
    CAC_x,CAC_y=t.pos()
    #CAC_heading=t.heading()
    t.fillcolor("yellow")
    t.begin_fill()
    t.end_fill()
    square(t,sz)
    #triangle(t,sz)
    cubeTab(t,sz,L)
    t.penup()
    t.forward(sz)
    t.right(90)
    t.forward(sz)
    t.pendown()
    square(t,sz)
    checkerboard(t,sz,checkerboard_rows_and_columns)
    t.penup()
    t.forward(2*sz)
    t.right(90)
    t.pendown()
    square(t,sz)
    cubeTab(t,sz,L)


def checkerboard(t,sz,n):
    '''Checkerboard function, that colors in a 5x5 box set.'''
    x, y = t.pos()
#     print (type(t.pos))
    '''The x and y coordinates will be oriented off of the box's point of origin.''' 
    checkerboard_x,checkerboard_y = t.pos()
    '''These variables are to keep track of the checkerboard box's point of origin.'''
    for i in range(1,n+1):
        for j in range(1,n+1):

            if (i+j)%2==0:
                t.fillcolor("yellow")
                
            else:
                t.fillcolor("blue")
            t.begin_fill()
            square(t,sz/n)
            t.end_fill()
            t.forward(sz/n) # This moves the turtle forward to draw another square. 

        t.penup()
        t.goto(x,(y-sz/n))
        y=y-sz/n
        t.pendown()
        t.fillcolor("")
    t.goto(checkerboard_x,checkerboard_y) #Go back to origin.

tim.penup()
tim.goto(origin_x,origin_y)
tim.pendown()
#square(tim,sz)
square(tim,side_length)
cubeTab(tim,side_length,trap_length) #This is the topmost square and trapezoid
#cubeTab(tim,side_length,trap_length)
checkerboard(tim,side_length,checkerboard_rows_and_columns)
tim.penup()

x=origin_x
#y=origin_y-(sz*2)
y=origin_y
y-=(side_length*2)
tim.goto(x,y)

B_with_tabs(tim,side_length,trap_length)
x-=side_length
y-=side_length
tim.penup()
tim.goto(x,y)
tim.left(180)

#print(tim.pos())
C_A_C_with_tabs(tim,side_length,trap_length)
tim.penup()
tim.right(90)
tim.forward(2*side_length)

tim.left(90)
tim.forward(2*side_length)
tim.left(90)

#***************************************************
# This doesn't work when you remove the animation. 
# B_with_tabs(tim,side_length,trap_length)
# tim.left(90)
# tim.backward(side_length)
#***************************************************

def inside_C_box_Pattern(t,side_length):
    t.penup()
    t.bgcolor="black"
    colors = ['red', 'yellow', 'green', 'purple', 'blue', 'orange']
    t.forward(side_length/2)
    t.left(90)
    t.forward(side_length/2)
    t.right(90)
    t.pendown()
    for x in range(int(side_length//3)):
        t.pencolor(colors[x % 6])
        t.width(x / 100 + 1)
        t.forward(x)
        t.left(59)
    t.penup()
    t.pencolor('black')

B_with_tabs(tim,side_length,trap_length)
#x-=side_length
#y-=side_length
tim.penup()
#tim.stamp()
tim.goto(x,y)
tim.left(90)
#tim.pendown()
inside_C_box_Pattern(tim,side_length)
tim.goto(x,y)
tim.left(90)
tim.pencolor('black')
tim.pendown()
tim.setheading(0)
tim.forward(side_length*2)
inside_C_box_Pattern(tim,side_length)
tim.goto(origin_x,origin_y)
tim.setheading(0)
#center_x = x + sz/2
#center_y = y + sz/2
tim.stamp()
tim.pendown()
#triangle(tim,side_length)
#print(tim.pos())
#tim.left(180)
screen.update()
turtle.done()




# import turtle
# tim = turtle.Turtle()
# screen=turtle.Screen()
# screen.tracer(0)
# side_length=150
# origin_x= -0
# origin_y= 300
# trap_length=side_length/5
# checkerboard_rows_and_columns=5
# tim.speed(0)
# n=5 #this is scalable
# 
# 
# 
# '''Creating a square with the turtle function, with a passed in variable  by the user. '''
# def square(t,side):
#     original_heading=t.heading()
#     t.pendown()
#     '''Draw one square of side length side with turtle t - then goes back to point of origin.'''
#     for i in range(4):
#         t.forward(side)
#         t.right(90)
#     t.setheading(original_heading)
# 
# def cubeTab(t,sz,L):
#     '''This function creates a trapezoid of length sz, in height of L.'''
#     t.pendown()
#     t.forward(sz)
#     t.left(120)
#     t.forward(L)
#     t.left(60)
#     t.forward(sz-(2*(L/2)))
#     t.left(60)
#     t.forward(L)
#     t.left(120)
# 
# # def B_square_decoration(t,sz):
# #     b_sq_x,b_sq_y=t.pos()
# #     for c in range(3):
# #         for d in range(3):
# #             for e in range(4):
# #                 for sq in range(4): #this the internal repeating square series
# #                     square(t,sz/4)
# #                     t.forward(sz/4)
# #                 t.right(90)
# #             t.forward(sz)
# 
# def B_square_decoration(t,sz,n):
#     b_sq_x,b_sq_y=t.pos()
#     original_heading=t.heading()
# 
#     for c in range(n):
#         for d in range(n):
#             for e in range(4):
#                 for sq in range(4):
#                     square(t,sz/4)
#                     t.forward(sz/4)
#                 t.right(90)
#             t.forward(sz)
# 
#         t.penup()
#         t.back(sz*n)
#         t.right(90)
#         t.forward(sz)
#         t.left(90)
#         t.pendown()
# 
#     t.goto(b_sq_x,b_sq_y)
#     t.setheading(original_heading)
# 
# 
# 
# #***************************************************
# #     for d in range(3):
# #             for e in range(4):
# #                 for sq in range(4): #this the internal repeating square series
# #                     square(t,sz/4)
# #                     t.forward(sz/4)
# #                 t.right(90)
# #             t.forward(sz)
# #***************************************************
# 
# #    t.stamp()            
# #     for e in range(4): This works so far...
# #         for sq in range(4): #this the internal repeating square series
# #             square(t,sz/4)
# #             t.forward(sz/4)
# #         t.right(90)
# 
# 
# 
# #     for e in range(4):
# #         for sq in range(4):
# #             square(t,sz/4)
# #             t.forward(sz/4)
# #         t.right(90) This code works - do NOT alter it.
# 
# def B_with_tabs(t,sz,L):
#     '''This creates the "B" box, with tabs on either side.'''
#     t.left(90)
#     cubeTab(t,sz,L)
#     t.forward(sz)
#     t.right(90)
#     square(t,sz)
#     B_square_decoration(t,sz/n,n)
#     t.forward(sz)
#     t.right(90)
#     cubeTab(t,sz,L)
#         
# def C_A_C_with_tabs(t,sz,L):
#     '''This creates the "C" boxes, with an "A" box in between.'''
#     t.fillcolor("yellow")
#     t.begin_fill()
#     t.end_fill()
#     square(t,sz)
#     cubeTab(t,sz,L)
#     t.penup()
#     t.forward(sz)
#     t.right(90)
#     t.forward(sz)
#     t.pendown()
#     square(t,sz)
#     checkerboard(t,sz,checkerboard_rows_and_columns)
#     t.penup()
#     t.forward(2*sz)
#     t.right(90)
#     t.pendown()
#     square(t,sz)
#     cubeTab(t,sz,L)
# 
# def checkerboard(t,sz,n):
#     '''Checkerboard function, that colors in a 5x5 box set.'''
#     x, y = t.pos()
# #     print (type(t.pos))
#     '''The x and y coordinates will be oriented off of the box's point of origin.''' 
#     checkerboard_x,checkerboard_y = t.pos()
#     '''These variables are to keep track of the checkerboard box's point of origin.'''
#     for i in range(1,n+1):
#         for j in range(1,n+1):
# 
#             if (i+j)%2==0:
#                 t.fillcolor("yellow")
#                 
#             else:
#                 t.fillcolor("blue")
#             t.begin_fill()
#             square(t,sz/n)
#             t.end_fill()
#             t.forward(sz/n) # This moves the turtle forward to draw another square. 
# 
#         t.penup()
#         t.goto(x,(y-sz/n))
#         y=y-sz/n
#         t.pendown()
#         t.fillcolor("")
#     t.goto(checkerboard_x,checkerboard_y) #Go back to origin.
# 
# tim.penup()
# tim.goto(origin_x,origin_y)
# tim.pendown()
# #square(tim,sz)
# square(tim,side_length)
# cubeTab(tim,side_length,trap_length) #This is the topmost square and trapezoid
# #cubeTab(tim,side_length,trap_length)
# checkerboard(tim,side_length,checkerboard_rows_and_columns)
# tim.penup()
# 
# x=origin_x
# #y=origin_y-(sz*2)
# y=origin_y
# y-=(side_length*2)
# tim.goto(x,y)
# 
# B_with_tabs(tim,side_length,trap_length)
# x-=side_length
# y-=side_length
# tim.penup()
# tim.goto(x,y)
# tim.left(180)
# 
# C_A_C_with_tabs(tim,side_length,trap_length)
# tim.penup()
# tim.right(90)
# tim.forward(2*side_length)
# 
# tim.left(90)
# tim.forward(2*side_length)
# tim.left(90)
# 
# #***************************************************
# # This doesn't work when you remove the animation. 
# # B_with_tabs(tim,side_length,trap_length)
# # tim.left(90)
# # tim.backward(side_length)
# #***************************************************
# 
# B_with_tabs(tim,side_length,trap_length)
# #x-=side_length
# #y-=side_length
# tim.penup()
# tim.goto(x,y-side_length*2)
# #tim.left(180)
# #print(tim.pos())
# screen.update()
# turtle.done()
# 
# 


# import turtle
# tim = turtle.Turtle()
# sz=100
# flip = 180
# right_ang = 90
# x= float(0.00)
# y= float(320.00)
# #trap_angle=120
# l=20
# horiz_x = float(-100.00)
# horiz_y = float(120)
# 
# tim.speed(0)
# 
# '''Creating a square with the turtle function, with a passed in variable  by the user. '''
# def square(t,side):
#     '''Draw one square of side length side with turtle t'''
#     for x in range(4):
#         #t.speed(0)
#         t.forward(side)
#         t.right(90)
# 
# def turtleTrapezoid(t,sz):
#     t.pendown()
#     t.forward(sz)
#     t.left(120)
#     t.forward(l)
#     t.left(60)
#     t.forward(sz-(2*(l/2)))
#     t.left(60)
#     t.forward(l)
#     t.left(120)
#     #t.penup()
#     #t.hideturtle()
# # 
# # tim.penup()
# # tim.goto(-(x),y)
# # tim.pendown()
# # square(tim,sz)
# # turtleTrapezoid(tim,sz)
# # tim.penup()
# # tim.goto(-x,y-200)
# #**************************************
# #tim.left(90)
# #tim.pendown()
# #turtleTrapezoid(tim,sz)
# #print (tim.pos())
# #tim.goto(-0.00,-0.00)
# #tim.goto(-0.00,150.00)
# 
# 
# for i in range(4):
#     #tim.speed(0)
#     tim.penup()
#     tim.goto(-x,y)
#     #print (tim.pos())
#     tim.pendown()
#     square(tim,sz)
#     y -= 100
# 
# y += 400
# tim.goto(-x,y)
# turtleTrapezoid(tim,sz)
# tim.goto(-0.00,120.00)
# tim.left(right_ang)
# turtleTrapezoid(tim,sz)
# tim.penup()
# tim.goto(100.00,220.00)
# tim.right(flip)
# tim.pendown()
# turtleTrapezoid(tim,sz)
# tim.penup()
# tim.goto(horiz_x,horiz_y)
# tim.left(right_ang)
# 
# for i in range(3):
#     tim.pendown()
#     square(tim,sz)
#     horiz_x+= 100
#     tim.goto(horiz_x,horiz_y)
#     tim.penup()
# tim.right(right_ang)
# turtleTrapezoid(tim,sz)
# #print(tim.pos())
# tim.penup()
# horiz_x-=100
# horiz_y-=100
# tim.goto(horiz_x,horiz_y)
# tim.pendown()
# turtleTrapezoid(tim,sz)
# tim.penup()
# horiz_x-=100
# horiz_y-=100
# tim.left(flip)
# tim.goto(horiz_x,horiz_y)
# tim.pendown()
# turtleTrapezoid(tim,sz)
# tim.penup()
# horiz_x-=100
# horiz_y+=100
# tim.goto(horiz_x,horiz_y)
# tim.pendown()
# turtleTrapezoid(tim,sz)
#     
# #     tim.goto(-x,y)
# #     print (tim.pos())
# #     tim.pendown()
# #     square(tim,sz)
# #     y = y-100
# 
# #     tim.penup()
# #     tim.goto(-x,y-200)
# #print (tim.pos())