# Simple Calculator
# By Krishnandu Sikdar

from tkinter import *

root = Tk()
root.title("Simple Calculator-By Krishnandu Sikdar")
root.geometry("300x400")

entry = Entry(root, width=16, font=('Arial', 24), borderwidth=2, relief='ridge')
entry.grid(row=0, column=0, columnspan=4, pady=10)

def click(btn):
    current = entry.get()
    entry.delete(0, END)
    entry.insert(0, current + str(btn))

def clear():
    entry.delete(0, END)

def equal():
    try:
        result = str(eval(entry.get()))
        entry.delete(0, END)
        entry.insert(0, result)
    except:
        entry.delete(0, END)
        entry.insert(0, "Error")

buttons = [
    '7','8','9','/',
    '4','5','6','*',
    '1','2','3','-',
    '0','.','=','+'
]

row_val = 1
col_val = 0
for b in buttons:
    if b == '=':
        Button(root, text=b, width=5, height=2, font=('Arial',18), command=equal).grid(row=row_val, column=col_val, padx=5, pady=5)
    else:
        Button(root, text=b, width=5, height=2, font=('Arial',18), command=lambda x=b: click(x)).grid(row=row_val, column=col_val, padx=5, pady=5)
    col_val += 1
    if col_val > 3:
        col_val = 0
        row_val += 1

Button(root, text='C', width=5, height=2, font=('Arial',18), command=clear).grid(row=row_val, column=0, columnspan=4, sticky="we", padx=5, pady=5)

root.mainloop()