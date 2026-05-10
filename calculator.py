# Simple Calculator using Python Tkinter

import tkinter as tk

# Function to update expression in entry box
def press(num):
    global expression
    expression = expression + str(num)
    equation.set(expression)

# Function to evaluate final expression
def equalpress():
    global expression
    try:
        total = str(eval(expression))
        equation.set(total)
        expression = total

    except:
        equation.set("Error")
        expression = ""

# Function to clear the entry box
def clear():
    global expression
    expression = ""
    equation.set("")

# Main window
gui = tk.Tk()
gui.title("Calculator")
gui.geometry("350x500")
gui.configure(bg="lightgray")

expression = ""
equation = tk.StringVar()

# Entry field
entry_field = tk.Entry(
    gui,
    textvariable=equation,
    font=("Arial", 24),
    bd=10,
    insertwidth=2,
    width=14,
    borderwidth=4,
    relief="ridge",
    justify="right"
)

entry_field.grid(row=0, column=0, columnspan=4, padx=10, pady=20)

# Button styling
btn_font = ("Arial", 18)
btn_width = 5
btn_height = 2

# Row 1
tk.Button(gui, text='7', fg='black', bg='white',
          command=lambda: press(7),
          height=btn_height, width=btn_width,
          font=btn_font).grid(row=1, column=0)

tk.Button(gui, text='8', fg='black', bg='white',
          command=lambda: press(8),
          height=btn_height, width=btn_width,
          font=btn_font).grid(row=1, column=1)

tk.Button(gui, text='9', fg='black', bg='white',
          command=lambda: press(9),
          height=btn_height, width=btn_width,
          font=btn_font).grid(row=1, column=2)

tk.Button(gui, text='/', fg='white', bg='orange',
          command=lambda: press('/'),
          height=btn_height, width=btn_width,
          font=btn_font).grid(row=1, column=3)

# Row 2
tk.Button(gui, text='4', fg='black', bg='white',
          command=lambda: press(4),
          height=btn_height, width=btn_width,
          font=btn_font).grid(row=2, column=0)

tk.Button(gui, text='5', fg='black', bg='white',
          command=lambda: press(5),
          height=btn_height, width=btn_width,
          font=btn_font).grid(row=2, column=1)

tk.Button(gui, text='6', fg='black', bg='white',
          command=lambda: press(6),
          height=btn_height, width=btn_width,
          font=btn_font).grid(row=2, column=2)

tk.Button(gui, text='*', fg='white', bg='orange',
          command=lambda: press('*'),
          height=btn_height, width=btn_width,
          font=btn_font).grid(row=2, column=3)

# Row 3
tk.Button(gui, text='1', fg='black', bg='white',
          command=lambda: press(1),
          height=btn_height, width=btn_width,
          font=btn_font).grid(row=3, column=0)

tk.Button(gui, text='2', fg='black', bg='white',
          command=lambda: press(2),
          height=btn_height, width=btn_width,
          font=btn_font).grid(row=3, column=1)

tk.Button(gui, text='3', fg='black', bg='white',
          command=lambda: press(3),
          height=btn_height, width=btn_width,
          font=btn_font).grid(row=3, column=2)

tk.Button(gui, text='-', fg='white', bg='orange',
          command=lambda: press('-'),
          height=btn_height, width=btn_width,
          font=btn_font).grid(row=3, column=3)

# Row 4
tk.Button(gui, text='0', fg='black', bg='white',
          command=lambda: press(0),
          height=btn_height, width=btn_width,
          font=btn_font).grid(row=4, column=0)

tk.Button(gui, text='.', fg='black', bg='white',
          command=lambda: press('.'),
          height=btn_height, width=btn_width,
          font=btn_font).grid(row=4, column=1)

tk.Button(gui, text='=', fg='white', bg='green',
          command=equalpress,
          height=btn_height, width=btn_width,
          font=btn_font).grid(row=4, column=2)

tk.Button(gui, text='+', fg='white', bg='orange',
          command=lambda: press('+'),
          height=btn_height, width=btn_width,
          font=btn_font).grid(row=4, column=3)

# Clear button
tk.Button(gui, text='C', fg='white', bg='red',
          command=clear,
          height=2, width=23,
          font=("Arial", 18)).grid(row=5, column=0, columnspan=4, pady=10)

# Run application
gui.mainloop()