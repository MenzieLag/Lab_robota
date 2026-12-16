import numpy as np
import matplotlib.pyplot as plt


def math_diagram(func,label="y = f(x)",x_min=-10,x_max=10):
    
    
    x = np.linspace(x_min,x_max)
    y=func(x)
    plt.figure(figsize=(8, 5))
    plt.plot(x, y, color="red", label=label) 

    plt.plot(x, y, color='red')

    plt.axhline(color='black')
    plt.axvline(color='black')

    plt.title('Графік математичної функції')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.grid(True)
    plt.legend(fontsize=12)
    plt.show()
    
    
numb= int(input("введіть номер "))  
if numb ==1:
    math_diagram(lambda x: np.cbrt(x), x_min=-8, x_max=8, label=r"$y = \sqrt[3]{x}$")
elif numb==2:
    math_diagram(lambda x: np.log(-x), x_min=-10, x_max=-1, label=r"$y = \ln(-x)$")
else:
    print("Щось пішло не так")