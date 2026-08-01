# Py"""
# Simple Calculator using Python and Tkinter
# Author: (Your Name)
# Description: A basic GUI calculator that supports addition, subtraction,
# multiplication, division, percentage, square, square root, sign change,
# decimals, clear, backspace and equals. The window can be resized and the
# buttons resize along with it.
# """

import tkinter as tk
import math

# ----------------------------
# Global variables
# ----------------------------
expression = ""  # this string keeps track of what the user has typed


# ----------------------------
# Functions
# ----------------------------

def update_display():
    """Updates the text shown on the calculator screen."""
    display_var.set(expression)


def button_click(value):
    """Called when a number or operator button is pressed.
    It simply adds the button's value to the expression."""
    global expression
    expression += str(value)
    update_display()


def clear_display():
    """Clears the expression and resets the display (C button)."""
    global expression
    expression = ""
    update_display()


def backspace():
    """Removes the last character from the expression (⌫ button)."""
    global expression
    expression = expression[:-1]
    update_display()


def clean_number(number):
    """Turns a float like 5.0 into '5' but keeps real decimals like 5.25.
    This just makes the results look nicer."""
    if number == int(number):
        return str(int(number))
    return str(number)


def calculate_result():
    """Evaluates the expression and shows the result.
    If something goes wrong (like dividing by zero), it shows 'Error'."""
    global expression
    try:
        calc_expression = expression.replace("×", "*").replace("÷", "/")
        result = eval(calc_expression)
        expression = clean_number(result)
    except ZeroDivisionError:
        expression = "Error"
    except Exception:
        expression = "Error"
    update_display()


def square_root():
    """Takes the square root of the current number on the display."""
    global expression
    try:
        number = float(expression)
        if number < 0:
            expression = "Error"
        else:
            expression = clean_number(math.sqrt(number))
    except Exception:
        expression = "Error"
    update_display()


def square_number():
    """Squares the current number on the display (x²)."""
    global expression
    try:
        number = float(expression)
        expression = clean_number(number ** 2)
    except Exception:
        expression = "Error"
    update_display()


def percent():
    """Converts the current number into a percentage (divides by 100)."""
    global expression
    try:
        number = float(expression)
        expression = clean_number(number / 100)
    except Exception:
        expression = "Error"
    update_display()


def toggle_sign():
    """Switches the current number between positive and negative (+/-)."""
    global expression
    try:
        number = float(expression)
        expression = clean_number(number * -1)
    except Exception:
        expression = "Error"
    update_display()


def key_press(event):
    """Lets the user type on the keyboard instead of clicking buttons.
    This runs automatically every time a key is pressed."""
    key = event.char

    if key.isdigit():
        button_click(key)
    elif key == "+":
        button_click("+")
    elif key == "-":
        button_click("-")
    elif key == "*":
        button_click("×")
    elif key == "/":
        button_click("÷")
    elif key == ".":
        button_click(".")
    elif key == "%":
        percent()


def enter_pressed(event):
    """Enter key works the same as the = button."""
    calculate_result()


def backspace_pressed(event):
    """Backspace key works the same as the ⌫ button."""
    backspace()


def escape_pressed(event):
    """Escape key works the same as the C button."""
    clear_display()


# ----------------------------
# Main Window Setup
# ----------------------------
window = tk.Tk()
window.title("Simple Calculator")
window.geometry("360x520")
window.minsize(300, 440)  # window can be resized but not smaller than this
window.configure(bg="#2C3E50")  # dark blue-gray background

# Let the window grow/shrink and pass that resizing down to its contents
window.grid_rowconfigure(0, weight=0)  # display row stays a fixed height
window.grid_rowconfigure(1, weight=1)  # button area grows with the window
window.grid_columnconfigure(0, weight=1)

# ----------------------------
# Display Area
# ----------------------------
display_var = tk.StringVar()
display_var.set("")

display_frame = tk.Frame(window, bg="#2C3E50")
display_frame.grid(row=0, column=0, sticky="nsew", padx=15, pady=15)
display_frame.grid_columnconfigure(0, weight=1)

display_label = tk.Label(
    display_frame,
    textvariable=display_var,
    font=("Consolas", 28),
    bg="#ECF0F1",
    fg="#2C3E50",
    height=2,
    anchor="e",
    padx=10
)
display_label.grid(row=0, column=0, sticky="nsew")

# ----------------------------
# Buttons Frame
# ----------------------------
buttons_frame = tk.Frame(window, bg="#2C3E50")
buttons_frame.grid(row=1, column=0, sticky="nsew", padx=10, pady=(0, 10))

# Make every row and column of the button grid stretch evenly.
# This is what makes the calculator responsive when the window is resized.
for i in range(6):
    buttons_frame.grid_rowconfigure(i, weight=1)
for i in range(4):
    buttons_frame.grid_columnconfigure(i, weight=1)

# Colors used for different types of buttons
NUMBER_COLOR = "#34495E"
OPERATOR_COLOR = "#E67E22"
FUNCTION_COLOR = "#C0392B"
EQUALS_COLOR = "#27AE60"
TEXT_COLOR = "#FFFFFF"
BUTTON_FONT = ("Arial", 16, "bold")


def make_button(text, row, col, color, command, colspan=1):
    """Creates and places a single button on the grid.
    This avoids repeating the same code for every button.
    sticky='nsew' + the grid weights above are what let each button
    stretch and fill its cell as the window is resized."""
    btn = tk.Button(
        buttons_frame,
        text=text,
        font=BUTTON_FONT,
        bg=color,
        fg=TEXT_COLOR,
        activebackground="#5D6D7E",
        relief="flat",
        bd=0,
        command=command
    )
    btn.grid(row=row, column=col, columnspan=colspan, padx=5, pady=5, sticky="nsew")
    return btn


# Row 0: Clear and Backspace
make_button("C", 0, 0, FUNCTION_COLOR, clear_display, colspan=2)
make_button("⌫", 0, 2, FUNCTION_COLOR, backspace, colspan=2)

# Row 1: square root, square, percent, divide
make_button("√", 1, 0, NUMBER_COLOR, square_root)
make_button("x²", 1, 1, NUMBER_COLOR, square_number)
make_button("%", 1, 2, NUMBER_COLOR, percent)
make_button("÷", 1, 3, OPERATOR_COLOR, lambda: button_click("÷"))

# Row 2: 7 8 9 ×
make_button("7", 2, 0, NUMBER_COLOR, lambda: button_click(7))
make_button("8", 2, 1, NUMBER_COLOR, lambda: button_click(8))
make_button("9", 2, 2, NUMBER_COLOR, lambda: button_click(9))
make_button("×", 2, 3, OPERATOR_COLOR, lambda: button_click("×"))

# Row 3: 4 5 6 -
make_button("4", 3, 0, NUMBER_COLOR, lambda: button_click(4))
make_button("5", 3, 1, NUMBER_COLOR, lambda: button_click(5))
make_button("6", 3, 2, NUMBER_COLOR, lambda: button_click(6))
make_button("-", 3, 3, OPERATOR_COLOR, lambda: button_click("-"))

# Row 4: 1 2 3 +
make_button("1", 4, 0, NUMBER_COLOR, lambda: button_click(1))
make_button("2", 4, 1, NUMBER_COLOR, lambda: button_click(2))
make_button("3", 4, 2, NUMBER_COLOR, lambda: button_click(3))
make_button("+", 4, 3, OPERATOR_COLOR, lambda: button_click("+"))

# Row 5: +/-, 0, ., =
make_button("±", 5, 0, NUMBER_COLOR, toggle_sign)
make_button("0", 5, 1, NUMBER_COLOR, lambda: button_click(0))
make_button(".", 5, 2, NUMBER_COLOR, lambda: button_click("."))
make_button("=", 5, 3, EQUALS_COLOR, calculate_result)

# ----------------------------
# Keyboard Support
# ----------------------------
window.bind("<Key>", key_press)
window.bind("<Return>", enter_pressed)
window.bind("<KP_Enter>", enter_pressed)  # Enter key on the numeric keypad
window.bind("<BackSpace>", backspace_pressed)
window.bind("<Escape>", escape_pressed)
window.focus_set()  # makes sure the window is ready to receive key presses

# ----------------------------
# Run the Application
# ----------------------------
window.mainloop()
