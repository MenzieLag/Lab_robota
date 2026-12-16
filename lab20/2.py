import tkinter as tk

root = tk.Tk()
root.title("Калькулятор")

a = tk.Entry(root, width=18, font=("", 18))
a.grid(row=0, column=0, columnspan=4, ipady=10)

def add(x):
    a.insert(tk.END, x)

def clear():
    a.delete(0, tk.END)

def calc():
    try:
        res = eval(a.get())
        a.delete(0, tk.END)
        a.insert(0, res)
    except:
        a.delete(0, tk.END)
        a.insert(0, "Помилка")

def make_btn(text, row, col):
    def click():
        add(text)
    btn = tk.Button(root, text=text, width=5, height=2, font=("", 18), command=click)
    btn.grid(row=row, column=col)

rows = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"],
]

for r in range(4):
    for c in range(4):
        ch = rows[r][c]
        if ch == "=":
            tk.Button(root, text="=", width=5, height=2, font=("", 18), command=calc).grid(row=r + 1, column=c)
        else:
            make_btn(ch, r + 1, c)

btn_c = tk.Button(root, text="C", width=20, height=2, font=("", 18), command=clear)
btn_c.grid(row=5, column=0, columnspan=4)

root.mainloop()
