import tkinter as tk
import math

# Keep track if the last action was evaluation (so typing a digit normally starts fresh)
just_evaluated = False

def is_plain_number(s: str) -> bool:
   # Return True if s is exactly a plain number (no operators, parentheses, etc.)
   try:
       float(s)
       return True
   except Exception:
       return False

def update_display(value):
   # Handles all button inputs (digits, operators, parentheses, functions)
   # - If "Error" is displayed, the next input replaces it.
   # - If we just evaluated a result, decide whether to start a fresh number
   #   (when user types a digit) or append the operator/function to the result.
   global just_evaluated
   current_text = display_var.get()

   if current_text == "Error":
       display_var.set(value)
       just_evaluated = False
       return

   if just_evaluated:
       if value.isdigit() or value == ".":
           # If display is a plain number (the result), start entering a new number
           if is_plain_number(current_text):
               display_var.set(value)
           else:
               # If display already has non-number characters appended (e.g. "25+"),
               # append the digit to the expression
               display_var.set(current_text + value)
           just_evaluated = False
           return
       else:
           # If user pressed an operator or function right after evaluation, append it
           display_var.set(current_text + value)
           just_evaluated = False
           return

   # Normal entry: replace leading "0" with a digit, otherwise append
   if current_text == "0" and value.isdigit():
       display_var.set(value)
   else:
       display_var.set(current_text + value)

def clear_display():
   # Reset the display to zero and clear the evaluated flag
   global just_evaluated
   display_var.set("0")
   just_evaluated = False

def backspace():
   # Delete last character from the display
   # If "Error" is shown, clear to "0"
   global just_evaluated
   s = display_var.get()

   if s == "Error":
       display_var.set("0")
       just_evaluated = False
       return

   # If we just evaluated, allow editing the shown result (stop evaluated mode)
   if just_evaluated:
       just_evaluated = False

   if len(s) <= 1:
       display_var.set("0")
   else:
       display_var.set(s[:-1])

def calculate_result():
   # Evaluate the expression shown in the display and show the result
   # - Auto-closes unmatched '('
   # - Uses a restricted eval environment exposing only safe functions
   global just_evaluated
   expr = display_var.get()

   # Auto-close unmatched '('
   open_parens = expr.count("(")
   close_parens = expr.count(")")
   if open_parens > close_parens:
       expr = expr + (")" * (open_parens - close_parens))

   try:
       # Allowed names for eval (prevents arbitrary builtins)
       allowed_names = {
           "sqrt": math.sqrt,
           "pow": pow,
           "abs": abs,
           "math": math
       }
       result = eval(expr, {"__builtins__": None}, allowed_names)

       # If result is a float with no fractional part, convert to int for cleaner display
       if isinstance(result, float) and result.is_integer():
           result = int(result)

       display_var.set(str(result))
       just_evaluated = True
   except Exception:
       display_var.set("Error")
       just_evaluated = False

# Create main window and UI
parent = tk.Tk()
parent.title("Calculator")

# StringVar stores the text shown in the calculator display
display_var = tk.StringVar()
display_var.set("0")

# Display label (shows the current expression or result)
display_label = tk.Label(parent, textvariable=display_var, font=("Arial", 24),
                        anchor="e", bg="lightgray", padx=10, pady=10)
display_label.grid(row=0, column=0, columnspan=4, sticky="we")

# Buttons for digits and basic operators
button_layout = [
   ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("/", 1, 3),
   ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("*", 2, 3),
   ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
   ("0", 4, 0), (".", 4, 1), ("=", 4, 2), ("+", 4, 3),
]

# Create and grid the buttons
for (text, row, col) in button_layout:
   if text == "=":
       cmd = calculate_result
   else:
       cmd = lambda t=text: update_display(t)
   button = tk.Button(parent, text=text, padx=20, pady=20, font=("Arial", 18),
                      command=cmd)
   button.grid(row=row, column=col, sticky="nsew")

# Configure rows and columns to expand
for i in range(7):
   parent.grid_rowconfigure(i, weight=1)
for j in range(4):
   parent.grid_columnconfigure(j, weight=1)

# Additional function buttons: clear, backspace, parentheses
clear_button = tk.Button(parent, text="C", padx=20, pady=20, font=("Arial", 18),
                        command=clear_display)
clear_button.grid(row=5, column=0, sticky="nsew")

back_button = tk.Button(parent, text="⌫", padx=20, pady=20, font=("Arial", 18),
                       command=backspace)
back_button.grid(row=5, column=1, sticky="nsew")

open_paren_button = tk.Button(parent, text="(", padx=20, pady=20, font=("Arial", 18),
                             command=lambda: update_display("("))
open_paren_button.grid(row=5, column=2, sticky="nsew")

close_paren_button = tk.Button(parent, text=")", padx=20, pady=20, font=("Arial", 18),
                              command=lambda: update_display(")"))
close_paren_button.grid(row=5, column=3, sticky="nsew")

# sqrt and power buttons
sqrt_button = tk.Button(parent, text="√", padx=20, pady=20, font=("Arial", 18),
                       command=lambda: update_display("sqrt("))
sqrt_button.grid(row=6, column=0, sticky="nsew")

power_button = tk.Button(parent, text="xʸ", padx=20, pady=20, font=("Arial", 18),
                        command=lambda: update_display("**"))
power_button.grid(row=6, column=1, sticky="nsew")

placeholder1 = tk.Label(parent, text="", bg="lightgray")
placeholder1.grid(row=6, column=2, sticky="nsew")
placeholder2 = tk.Label(parent, text="", bg="lightgray")
placeholder2.grid(row=6, column=3, sticky="nsew")

parent.mainloop()