from colortools import *
import os
try:
    import tkinter as tk # Python 3.x
except ImportError:
    try:
        import Tkinter as tk # type: ignore # Python 2.x
    except ImportError:
        print("tkinter not installed. fuck you")
        exit(1)
try:
    import numpy as np
except ImportError:
    print("numpy not installed. fuck you")
    exit(1)

# global variables
color = "#000000"
root = tk.Tk()
wavelength = tk.IntVar()
entry = tk.Entry(root, textvariable=wavelength)
canvas = tk.Canvas(root, width=200, height=200)
color_container = canvas.create_rectangle(10,10,190,190,outline ="black",fill =color,width = 2)

def on_key_press(event):
    try:
        color = wavelength_to_rgb(wavelength.get())
    except:
        color = "#000000"
    canvas.itemconfig(color_container, fill=color)
    return

def main() -> None:
    width = 400
    height = 300
    dir_path = os.path.dirname(os.path.realpath(__file__))
    root.iconphoto(False, tk.PhotoImage(file=f"{dir_path}\\icon.png"))
    root.geometry(f"{width}x{height}")
    root.title("Wavelength Visualiser")

    tk.Label(root, text="Light wavelength in nm").grid(row=0, column=0)
    wavelength.set(0)
    entry.grid(row=0, column=1)
    
    canvas.grid(row=1, column=0)

    root.bind("<KeyPress>", on_key_press)

    root.mainloop()

    return

if __name__ == "__main__":
    main()
    exit(0)
