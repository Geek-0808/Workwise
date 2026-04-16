import tkinter as tk

root = tk.Tk()
root.attributes("-fullscreen", True, "-topmost", True, "-disabled", True)

time_interrupt = 5000 # Time screen is active in ms
root.after(time_interrupt, root.destroy)

root.mainloop()