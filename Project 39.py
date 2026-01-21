import tkinter as tk

def convert_to_cm():
    try:
        inches = float(entry_inches.get())
        centimeters = inches * 2.54
        result_label.config(text=f"{centimeters:.2f} cm")
    except:
        result_label.config(text="Please enter a valid number!")

window = tk.Tk()
window.title("Length Converter App")
window.geometry("400x400")
window.configure(bg="#F0F8FF")

title_label = tk.Label(
    window,
    text="Inches to Centimeters Converter",
    font=("Arial", 16, "bold"),
    bg="#F0F8FF",
    fg="#2C3E50"
)
title_label.pack(pady=20)

input_label = tk.Label(
    window,
    text="Enter length in inches:",
    font=("Arial", 12),
    bg="#F0F8FF",
    fg="#34495E"
)
input_label.pack(pady=10)

entry_inches = tk.Entry(window, font=("Arial", 12), width=20, bg="#FFFFFF")
entry_inches.pack(pady=5)

convert_button = tk.Button(window,
    text="Convert",
    font=("Arial", 12, "bold"),
    bg="#1ABC9C",
    fg="white",
    command=convert_to_cm)
convert_button.pack(pady=15)

result_label = tk.Label(window,
    text="",
    font=("Arial", 14),
    bg="#F0F8FF",
    fg="#E74C3C")
result_label.pack(pady=20)

window.mainloop()
