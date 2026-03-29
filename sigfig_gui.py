import tkinter as tk
from tkinter import ttk, messagebox

from sigfiglib import calculate_with_sig_figs


def on_calculate():
    a_text = entry_a.get().strip()
    b_text = entry_b.get().strip()
    operation = op_var.get().strip()

    if not a_text or not b_text:
        messagebox.showerror("Input Error", "Please enter both Number A and Number B.")
        return

    try:
        result = calculate_with_sig_figs(a_text, b_text, operation)
    except ValueError as error:
        messagebox.showerror("Input Error", str(error))
        return
    except ZeroDivisionError as error:
        messagebox.showerror("Math Error", str(error))
        return

    label_raw.config(text=f"Raw result: {result.raw_result}")
    label_sig.config(text=f"Significant figures -> A: {result.sig_figs_a}, B: {result.sig_figs_b}")
    label_rule.config(text=f"Rule used: {result.explanation}")
    label_rounded.config(text=f"Rounded result: {result.rounded_result}")


root = tk.Tk()
root.title("Significant Figures Calculator")
root.geometry("650x300")
root.resizable(False, False)

main = ttk.Frame(root, padding=15)
main.grid(row=0, column=0, sticky="nsew")

ttk.Label(main, text="Number A:").grid(row=0, column=0, sticky="w", pady=5)
entry_a = ttk.Entry(main, width=25)
entry_a.grid(row=0, column=1, pady=5, sticky="w")

ttk.Label(main, text="Number B:").grid(row=1, column=0, sticky="w", pady=5)
entry_b = ttk.Entry(main, width=25)
entry_b.grid(row=1, column=1, pady=5, sticky="w")

ttk.Label(main, text="Operation:").grid(row=2, column=0, sticky="w", pady=5)
op_var = tk.StringVar(value="+")
combo_op = ttk.Combobox(
    main,
    textvariable=op_var,
    state="readonly",
    width=8,
    values=["+", "-", "×", "÷"]
)
combo_op.grid(row=2, column=1, sticky="w", pady=5)
combo_op.current(0)

btn_calculate = ttk.Button(main, text="Calculate", command=on_calculate)
btn_calculate.grid(row=3, column=0, columnspan=2, pady=10)

label_raw = ttk.Label(main, text="Raw result: ")
label_raw.grid(row=4, column=0, columnspan=2, sticky="w", pady=4)

label_sig = ttk.Label(main, text="Significant figures -> A: , B: ")
label_sig.grid(row=5, column=0, columnspan=2, sticky="w", pady=4)

label_rule = ttk.Label(main, text="Rule used: ", wraplength=600, justify="left")
label_rule.grid(row=6, column=0, columnspan=2, sticky="w", pady=4)

label_rounded = ttk.Label(main, text="Rounded result: ")
label_rounded.grid(row=7, column=0, columnspan=2, sticky="w", pady=4)

root.mainloop()