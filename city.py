from turtle import *

def sky():
    up()
    goto(-250,-250)
    down()
    color('light blue')
    begin_fill()
    for i in range(4):
        forward(500)
        left(90)
    end_fill()

def earth():
    up()
    goto(-250,-250)
    down()
    color('green')
    begin_fill()
    for i in range(2):
        forward(500)
        left(90)
        forward(200)
        left(90)
    end_fill()

def shop():
    up()
    goto(-180,-50)
    down()
    color('black',"grey")
    begin_fill()
    for i in range(2):
        forward(80)
        left(90)
        forward(60)
        left(90)
    end_fill()
    windows(1, -170, -30)
    up()
    goto(-130, -50)
    down()
    color('black',"brown")
    begin_fill()
    for i in range(2):
        forward(20)
        left(90)
        forward(40)
        left(90)

def home(color_f,x,y):
    up()
    goto(x,y)
    down()
    color('black',color_f)
    begin_fill()
    forward(60)
    left(90)
    forward(60)
    left(30)
    forward(60)
    left(120)
    forward(60)
    left(30)
    forward(60)
    left(90)
    end_fill()
    windows(2,x + 10, y + 20)

def sun():
    up()
    goto(-200,180)
    down()
    color('yellow')
    begin_fill()
    circle(30)
    end_fill()

def windows(count,x,y):
    color('blue')
    for i in range(count):
        up()
        goto(x,y)
        down()
        begin_fill()
        for g in range(4):
            forward(15)
            left(90)
        end_fill()
        x += 25

def cloud(x,y):
    color('white')
    for i in range(3):
        up()
        goto(x,y)
        down()
        begin_fill()
        circle(25)
        end_fill()
        x += 25
        
def path():
    up()
    goto(80,-250)
    down()
    color('peru')
    begin_fill()
    for i in range(2):
        forward(40)
        left(120)
        forward(230)
        left(60)
    end_fill()

def slide():
    up()
    goto(170,-160)
    down()
    color('purple')
    begin_fill()
    for i in range(2):
        forward(20)
        left(90)
        forward(50)
        left(90)
    end_fill()
    right(270)
    forward(50)
    color('yellow')
    begin_fill()
    for i in range(2):
        left(135)
        forward(60)
        left(45)
        forward(10)
    end_fill()

def river():
    up()
    goto(-180,-250)
    down()
    color('blue')
    begin_fill()
    for i in range(2):
        forward(50)
        left(120)
        forward(230)
        left(60)
    end_fill()

def draw_city():
    sky()
    earth()
    sun()
    shop()
    home("brown",100,-50)
    home('red',-120,-190)
    cloud(-200,150)
    cloud(-60,130)
    cloud(120,160)
    path()
    river()
    slide()
