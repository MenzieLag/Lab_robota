import math
a=0.7
b=0.05
x=0.5
R=math.pow(x,2) * (x+1)/b - math.pow(math.sin(x+2),2)
s=math.sqrt((x*b)/a) + math.cos((x+b)**3)**2
print(f"R= {R}\ns= {s}")
