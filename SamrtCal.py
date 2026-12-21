import tkinter as tk
from tkinter import ttk
import math

root = tk.Tk()
root.title("Master_Calculator")
root.geometry("400x750")
root.resizable(False, False)

# Calculator display
expression = tk.StringVar()

display = tk.Entry(
    root,
    textvariable=expression,
    font=("Arial", 20),
    justify="right",
    bd=8,bg="red")
display.pack(fill="x", padx=10, pady=15)


# Mathematical functions
def calculate():
    try:
        result = eval(
            expression.get(),
            {"_builtins_": {}},
            {
                "sqrt": math.sqrt,
                "sin": math.sin,
                "cos": math.cos,
                "tan": math.tan,
                "log": math.log10,
                "ln": math.log,
                "pi": math.pi,
                "e": math.e,
                "factorial": math.factorial,
                "radians": math.radians,
                "degrees": math.degrees,
                "abs": abs,
                "pow": pow })
        expression.set(str(result))

    except Exception:
        expression.set("Error")


def press(value):
    expression.set(expression.get() + str(value))


def clear():
    expression.set("")


def backspace():
    expression.set(expression.get()[:-1])


# Calculator tabs
notebook = ttk.Notebook(root)
notebook.pack(expand=True, fill="both", padx=10, pady=10)

simple_tab = tk.Frame(notebook)
scientific_tab = tk.Frame(notebook)
gst_tab = tk.Frame(notebook)

notebook.add(simple_tab, text="Simple")
notebook.add(scientific_tab, text="Scientific")
notebook.add(gst_tab, text="GST")


# Button creation function
def create_buttons(parent, buttons, columns=4):

    for index, value in enumerate(buttons):

        row = index // columns
        col = index % columns

        if value == "=":
            command = calculate
        elif value == "C":
            command = clear
        elif value == "DEL":
            command = backspace
        else:
            command = lambda v=value: press(v)

        tk.Button(
            parent,
            text=value,
            font=("Arial", 15),
            bg=("red"),
            width=7,
            height=2,
            command=command).grid(row=row, column=col, padx=3, pady=4)


# SIMPLE CALCULATOR
simple_buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "C", "+",
    "DEL", "(", ")", "="]

create_buttons(simple_tab, simple_buttons)


# SCIENTIFIC CALCULATOR
scientific_buttons = [
    "7", "8", "9", "/",
    "4", "5", "6", "*",
    "1", "2", "3", "-",
    "0", ".", "C", "+",
    "sqrt(", "pi", "e", "**",
    "sin", "cos", "tan", "log",
    "ln", "factorial", "radians", "degrees",
    "(", ")", "DEL", "="]

create_buttons(scientific_tab, scientific_buttons)


# GST CALCULATOR

tk.Label(
    gst_tab,
    text="GST CALCULATOR",
    font=("Arial", 20, "bold"), bg="red").pack(pady=20)

tk.Label(gst_tab, text="Enter Amount").pack()

amount_entry = tk.Entry(gst_tab, font=("Arial", 16), bg="red")
amount_entry.pack(pady=10)

tk.Label(gst_tab, text="GST Rate (%)").pack()

gst_rate = ttk.Combobox(
    gst_tab,
    values=["5", "12", "18", "28"],
    font=("Arial", 14))

gst_rate.set("18")
gst_rate.pack(pady=10)

gst_result = tk.Label(
    gst_tab,
    text="GST Result",
    font=("Arial", 15),
    justify="left")
gst_result.pack(pady=20)


def calculate_gst():

    try:
        amount = float(amount_entry.get())
        rate = float(gst_rate.get())

        gst = amount * rate / 100
        total = amount + gst

        gst_result.config(
            text=f"Original Amount: ₹{amount:.2f}\n"
                 f"GST Amount: ₹{gst:.2f}\n"
                 f"Total Amount: ₹{total:.2f}\n"
                 f"CGST: ₹{gst/2:.2f}\n"
                 f"SGST: ₹{gst/2:.2f}")

    except ValueError:
        gst_result.config(text="Please enter valid values")


tk.Button(
    gst_tab,
    text="Calculate GST",
    font=("Arial", 15), bg="red",
    command=calculate_gst).pack(pady=15)


#WWeight_Calculator
weight_tab = ttk.Frame(notebook)
notebook.add(weight_tab, text="Weight")

tk.Label(weight_tab, text="Enter Weight (KG)").pack(pady=15)

weight_entry = tk.Entry(weight_tab)
weight_entry.pack()

def weight_calculate():
    try:
        kg = float(weight_entry.get())

        grams = kg * 1000
        pounds = kg * 2.20462
        ounces = kg * 35.274

        weight_result.config(
            text=f"Kilograms: {kg:.2f} kg\n"
                 f"Grams: {grams:.2f} g\n"
                 f"Pounds: {pounds:.2f} lb\n"
                 f"Ounces: {ounces:.2f} oz"
        )

    except ValueError:
        messagebox.showerror("Error", "Enter valid weight")

tk.Button(
    weight_tab,
    text="Convert Weight",
    command=weight_calculate,
    bg="red",
    fg="white"
).pack(pady=15)

weight_result = tk.Label(weight_tab, text="", font=("Arial", 13))
weight_result.pack(pady=10)



root.mainloop()



