import tkinter as tk


# --- Functions ---
def button_click(char):
    # Appends the clicked character to the display
    current = entry.get()
    entry.delete(0, tk.END)
    entry.insert(0, str(current) + str(char))


def button_clear():
    # Clears the entire display
    entry.delete(0, tk.END)


def button_equal():
    # Evaluates the mathematical string safely
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")


# --- UI Setup ---
root = tk.Tk()
root.title("A simple gui calculator group3")
root.geometry("320x420")  # Set a fixed, clean starting size
root.configure(bg="#f0f0f0")  # Soft light gray background for the window

# Display Entry Box
entry = tk.Entry(
    root, font=("Helvetica", 24), justify="right", bd=4, relief="flat"
)
entry.grid(row=0, column=0, columnspan=4, padx=15, pady=20, sticky="nsew")

# --- Button Layout & Colors ---
# Format: (Text, Row, Column, Background Color, Text Color)
buttons = [
    ("7", 1, 0, "#ffffff", "#000000"),
    ("8", 1, 1, "#ffffff", "#000000"),
    ("9", 1, 2, "#ffffff", "#000000"),
    ("/", 1, 3, "#e0e0e0", "#000000"),
    ("4", 2, 0, "#ffffff", "#000000"),
    ("5", 2, 1, "#ffffff", "#000000"),
    ("6", 2, 2, "#ffffff", "#000000"),
    ("*", 2, 3, "#e0e0e0", "#000000"),
    ("1", 3, 0, "#ffffff", "#000000"),
    ("2", 3, 1, "#ffffff", "#000000"),
    ("3", 3, 2, "#ffffff", "#000000"),
    ("-", 3, 3, "#e0e0e0", "#000000"),
    ("C", 4, 0, "#ff4d4d", "#ffffff"),
    ("0", 4, 1, "#ffffff", "#000000"),
    ("=", 4, 2, "#ff9500", "#ffffff"),
    ("+", 4, 3, "#e0e0e0", "#000000"),
]

# --- Build Buttons ---
for text, row, col, bg_color, fg_color in buttons:
    # Assign the correct function based on the button text
    if text == "C":
        action = button_clear
    elif text == "=":
        action = button_equal
    else:
        # The default argument 't=text' ensures each button remembers its own value
        action = lambda t=text: button_click(t)

    btn = tk.Button(
        root,
        text=text,
        font=("Helvetica", 16, "bold"),
        bg=bg_color,
        fg=fg_color,
        command=action,
        relief="groove",
        bd=1,
    )
    btn.grid(row=row, column=col, padx=3, pady=3, sticky="nsew")

# --- Grid Weights (Makes everything scale nicely) ---
root.grid_rowconfigure(0, weight=2)  # Give display a bit more vertical space
for i in range(1, 5):
    root.grid_rowconfigure(i, weight=1)
for i in range(4):
    root.grid_columnconfigure(i, weight=1)

root.mainloop()