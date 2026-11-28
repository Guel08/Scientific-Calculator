import tkinter as tk
from tkinter import messagebox
import math

# ---------- SCIENTIFIC FUNCTIONS ----------

def factorial(x):
    if x < 0 or x != int(x):
        raise ValueError("factorial needs a whole number >= 0")
    return math.factorial(int(x))

def build_namespace(use_degrees, ans):
    if use_degrees:
        sin = lambda x: math.sin(math.radians(x))
        cos = lambda x: math.cos(math.radians(x))
        tan = lambda x: math.tan(math.radians(x))
        asin = lambda x: math.degrees(math.asin(x))
        acos = lambda x: math.degrees(math.acos(x))
        atan = lambda x: math.degrees(math.atan(x))
    else:
        sin, cos, tan = math.sin, math.cos, math.tan
        asin, acos, atan = math.asin, math.acos, math.atan

    return {
        "sin": sin, "cos": cos, "tan": tan,
        "asin": asin, "acos": acos, "atan": atan,
        "log10": math.log10,   # log button
        "log": math.log,       # ln button
        "sqrt": math.sqrt,
        "abs": abs,
        "fact": factorial,
        "pi": math.pi,
        "e": math.e,
        "ans": ans,
    }
    
# ---------- END OF SCIENTIFIC FUNCTIONS ----------

# ---------- WINDOW, COLORS, HEADER, AND DISPLAY ----------
# ---------- COLORS ----------
bg_color = "#E9EEF0"
number_color = "#FFFFFF"
function_color = "#D5E0E3"
display_color = "#DCE7DC"
text_color = "#25343A"
gray_color = "#87949A"
border_color = "#BCCACD"

# ---------- WINDOW ----------
window = tk.Tk()
window.title("Scientific Calculator")
window.geometry("500x760")
window.resizable(False, False)
window.configure(bg=bg_color)

screen_text = tk.StringVar()
angle_mode = tk.StringVar(value="DEG")
answer = 0

# ADDED: variables that calculate() needs
use_degrees = tk.BooleanVar(value=True)
last_answer = 0

# ---------- HEADER ----------
header = tk.Frame(window, bg=bg_color)
header.pack(fill="x", padx=20, pady=(16, 7))


tk.Label(
    header,
    text="SCIENTIFIC CALCULATOR",
    font=("Arial", 17, "bold"),
    bg=bg_color,
    fg=text_color
).pack(fill="x")

# THIS SHOWS "STANDARD | SCIENTIFIC MODE  •  DEG or RAD)
header_text = tk.StringVar()

def update_header():
    header_text.set(f"STANDARD | SCIENTIFIC MODE  •  {angle_mode.get()}")

update_header()
tk.Label(
    header,
    textvariable=header_text,
    text="STANDARD | SCIENTIFIC MODE",
    font=("Arial", 9),
    bg=bg_color,
    fg=gray_color
).pack(pady=(4, 0))

# ---------- DISPLAY (ADDED) ----------
display_frame = tk.Frame(window, bg=display_color,
                            highlightbackground=border_color, highlightthickness=2)
display_frame.pack(fill="x", padx=20, pady=(10, 13))

tk.Label(display_frame, text="EXPRESSION", font=("Arial", 9, "bold"),
        bg=display_color, fg=gray_color).pack(anchor="w", padx=14, pady=(9, 0))

display = tk.Entry(display_frame, textvariable=screen_text, font=("Arial", 25),
                justify="right", bg=display_color, fg=text_color,
                relief="flat", bd=0)
display.pack(fill="x", padx=14, pady=(7, 12), ipady=7)

# ----------- END OF WINDOW, COLORS, HEADER, AND DISPLAY ----------

# ---------- BUTTONS ----------
def press(value):
    display.insert(tk.END, value)

def clear():
    display.delete(0, tk.END)
    
def change_angle():
    use_degrees.set(not use_degrees.get())
    angle_mode.set("DEG" if use_degrees.get() else "RAD")
    update_header()

def backspace():
    display.delete(len(display.get()) - 1, tk.END)

def calculate():
    global last_answer
    expression = display.get()
    if not expression:
        return
    try:
        result = eval(expression, {"__builtins__": {}},
                    build_namespace(use_degrees.get(), last_answer))
        if isinstance(result, float) and result.is_integer():
            result = int(result)
        last_answer = result
        clear()
        display.insert(0, str(result))
    except ZeroDivisionError:
        messagebox.showerror("Error", "Cannot divide by zero")
    except Exception:
        messagebox.showerror("Error", "SYNTAX ERROR")

# ---------- BUTTONS: (label, text to insert) ----------
layout = [
    [("√", "sqrt("), ("x²", "**2"), ("xʸ", "**"), ("log", "log10("), ("ln", "log(")],
    [("sin", "sin("), ("cos", "cos("), ("tan", "tan("), ("π", "pi"), ("e", "e")],
    [("1/x", "1/("), ("x!", "fact("), ("(", "("), (")", ")"), ("DEG/RAD", None)],
    [("7", "7"), ("8", "8"), ("9", "9"), ("DEL", None), ("AC", None)],
    [("4", "4"), ("5", "5"), ("6", "6"), ("×", "*"), ("÷", "/")],
    [("1", "1"), ("2", "2"), ("3", "3"), ("+", "+"), ("−", "-")],
    [("0", "0"), (".", "."), ("Ans", "ans"), ("=", None), ("⌫", None)],
]

special = { "DEL": backspace, "⌫": backspace, "AC": clear, "=": calculate, "DEG/RAD": change_angle, }
# ---------- BUTTON AREA ----------
button_frame = tk.Frame(window, bg=bg_color)
button_frame.pack(fill="both", expand=True, padx=18, pady=(3, 15))

for column in range(5):
    button_frame.columnconfigure(column, weight=1)
for row in range(7):
    button_frame.rowconfigure(row, weight=1)

for r, row in enumerate(layout):
    for c, (label, text) in enumerate(row):
        if label in special:
            cmd = special[label]
        else:
            cmd = lambda t=text: press(t)

        color = number_color if (label.isdigit() or label == ".") else function_color
        size = 16 if label.isdigit() else (11 if len(label) > 3 else 12)

        tk.Button(button_frame, text=label, font=("Arial", size, "bold"),
                bg=color, fg=text_color, activebackground="#C4D2D5",
                activeforeground=text_color, relief="flat", bd=0,
                cursor="hand2", command=cmd
                ).grid(row=r, column=c, sticky="nsew", padx=4, pady=4)

window.mainloop()