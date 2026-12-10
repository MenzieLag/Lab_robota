from turtle import *
setx(-150)
fillcolor("orange")
begin_fill()
pendown()
for _ in range(4):
    forward(300)
    right(90)
end_fill()

fillcolor("gray")
begin_fill()
right(-45)
forward(212)
right(90)
forward(212)
end_fill()

penup()
setposition(-32.5,-300)
pendown()
fillcolor("black")
begin_fill()
right(-135)
for _ in range(2):
    forward(125)
    right(90)
    forward(65)
    right(90)
end_fill()

penup()
setposition(-120,-200)
pendown()
fillcolor("lightblue")
begin_fill()
for _ in range(4):
    forward(70)
    right(90)

penup()    
setposition(50,-200)
pendown()
for _ in range(4):
    forward(70)
    right(90)
end_fill()

penup()
setposition(-500,-500)
done()