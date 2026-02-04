import tkinter as tk
import random

def calculate_compatibility():
    # Get names from the input boxes
    name1 = entry1.get()
    name2 = entry2.get()
    
    if name1 and name2:
        # Generate a random percentage
        score = random.randint(50, 100) 
        result_label.config(text=f"{name1} & {name2}:\n{score}% Compatible! ❤️")
    else:
        result_label.config(text="Please enter both names!")

# Setup the Window
root = tk.Tk()
root.title("Compatibility Calculator")
root.geometry("800x700")
root.configure(bg="#ffe6e6") # Light pink background

# Interface Elements
tk.Label(root, text="Enter Name 1:", bg="#ffe6e6").pack(pady=5)
entry1 = tk.Entry(root)
entry1.pack()

tk.Label(root, text="Enter Name 2:", bg="#ffe6e6").pack(pady=5)
entry2 = tk.Entry(root)
entry2.pack()

# The Button
calc_button = tk.Button(root, text="Check Compatibility", command=calculate_compatibility, bg="#ff4d4d", fg="white")
calc_button.pack(pady=20)

# The Result Label
result_label = tk.Label(root, text="", font=("Helvetica", 14, "bold"), bg="#ffe6e6")
result_label.pack(pady=10)

root.mainloop()