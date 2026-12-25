
import tkinter as tk
from tkinter import messagebox

# Create main window
root = tk.Tk()
root.title("Python Calculator")
root.geometry("350x480")
root.resizable(False, False)
root.configure(bg="#222222")

# Input display
expression = ""

display = tk.Entry(
    root,
    font=("Arial", 24),
    borderwidth=5,
    relief="ridge",
    justify="right"
)
display.pack(fill="both", padx=10, pady=20, ipady=15)


# Button click function
def button_click(value):
    global expression
    expression += str(value)
    display.delete(0, tk.END)
    display.insert(tk.END, expression)


# Clear function
def clear():
    global expression
    expression = ""
    display.delete(0, tk.END)


# Calculation function
def calculate():
    global expression

    try:
        result = eval(expression)

        display.delete(0, tk.END)
        display.insert(tk.END, str(result))

        expression = str(result)

    except ZeroDivisionError:
        messagebox.showerror("Error", "Cannot divide by zero!")
        clear()

    except Exception:
        messagebox.showerror("Error", "Invalid Input!")
        clear()


# Button layout
buttons = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"]
]

# Create buttons
for row in buttons:
    frame = tk.Frame(root, bg="#222222")
    frame.pack(expand=True, fill="both")

    for button in row:

        if button == "=":
            btn = tk.Button(
                frame,
                text=button,
                font=("Arial", 18),
                bg="#27ae60",
                fg="white",
                command=calculate
            )

        else:
            btn = tk.Button(
                frame,
                text=button,
                font=("Arial", 18),
                bg="#444444",
                fg="white",
                command=lambda x=button: button_click(x)
            )

        btn.pack(side="left", expand=True, fill="both", padx=3, pady=3)


# Clear button
clear_button = tk.Button(
    root,
    text="CLEAR",
    font=("Arial", 16),
    bg="#e74c3c",
    fg="white",
    command=clear
)
clear_button.pack(fill="both", padx=10, pady=10, ipady=8)


# Run application
root.mainloop()
