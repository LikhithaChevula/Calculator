import tkinter as tk

def press(key):
    entry.insert(tk.END, key)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        clear()
        entry.insert(0, result)
    except:
        clear()
        entry.insert(0, "Error")

# Create window
root = tk.Tk()
root.title("Calculator")
root.geometry("300x400")
root.resizable(False, False)

# Entry field
entry = tk.Entry(root, font=("Arial", 20), borderwidth=5, relief="ridge", justify="right")
entry.pack(fill="x", padx=10, pady=10)

# Buttons layout
buttons = [
    '7', '8', '9', '/',
    '4', '5', '6', '*',
    '1', '2', '3', '-',
    '0', '.', '=', '+'
]

frame = tk.Frame(root)
frame.pack()

row = 0
col = 0

for btn in buttons:
    if btn == "=":
        tk.Button(frame, text=btn, width=10, height=2,
                  command=calculate).grid(row=row, column=col, columnspan=2)
        col += 1
    else:
        tk.Button(frame, text=btn, width=5, height=2,
                  command=lambda b=btn: press(b)).grid(row=row, column=col)

    col += 1
    if col > 3:
        col = 0
        row += 1

# Clear button
tk.Button(root, text="C", width=20, height=2, command=clear).pack(pady=10)

root.mainloop()
