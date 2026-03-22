import tkinter as tk
from tkinter import scrolledtext

def update_colors(event=None):
    # 1. Clear old colors so it doesn't lag
    editor.tag_remove("keyword", "1.0", tk.END)
    
    # 2. Find the word 'set'
    start = "1.0"
    while True:
        # Search for 'set' starting from the beginning
        pos = editor.search("set", start, stopindex=tk.END)
        if not pos:
            break
        
        # 3. Tag the word 'set' (it is 3 characters long)
        end = f"{pos}+{len('set')}c"
        editor.tag_add("keyword", pos, end)
        start = end

# --- Setup the Window ---
root = tk.Tk()
root.title("FlowScript Editor v1.0")

# --- Design the Editor (VS Code Style) ---
editor = scrolledtext.ScrolledText(root, bg="#1e1e1e", fg="#d4d4d4", 
                                   insertbackground="white", font=("Consolas", 14))
editor.pack(fill="both", expand=True)

# --- Define the "Paintbrush" ---
editor.tag_config("keyword", foreground="#C586C0") # VS Code Pink/Magenta

# --- The "Sensor" (Triggers every time you release a key) ---
editor.bind("<KeyRelease>", update_colors)

root.mainloop()
root.title("🌊 FlowScript IDE v1.0 | Developer Edition")
