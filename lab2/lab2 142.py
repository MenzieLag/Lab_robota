sides=int(input())
if sides == 0:
    print("That's a circle ")
    
elif sides == 3 :
    print("That's a triangle.")
    
elif sides == 4 :
    print("That's a quadrilateral.")
    
elif sides == 5:
    print("That's a pentagon.")
    
elif sides == 6:
    print("That's a hexagon.")
    
else:
    print("That number of sides is not supported by this program.")