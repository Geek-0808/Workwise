import tkinter as tk
from PIL import ImageTk, Image

# Create a new window
window = tk.Tk()

# Set the window title
window.title("Welcome")

# Set the window to full screen
window.attributes('-fullscreen', True)

# Load the background image
bg_image = Image.open("102.png")
bg_photo = ImageTk.PhotoImage(bg_image)

# Create a canvas to display the background image
canvas = tk.Canvas(window, width=bg_image.width, height=bg_image.height)
canvas.pack(fill=tk.BOTH, expand=True)

# Add the background image to the canvas
canvas.create_image(0, 0, image=bg_photo, anchor=tk.NW)

# Create a label to display the timer
timer_label = tk.Label(canvas, text="", font=("Helvetica", 40), fg="#1bdaff", bg="#8c52ff")
timer_label.pack(padx=0.5, pady=0.5)

# Define a function to update the timer label
def update_timer(time_in_seconds):
    # Calculate the minutes and seconds
    minutes = time_in_seconds // 60
    seconds = time_in_seconds % 60
    # Update the timer label
    timer_label.config(text="{:02d}:{:02d}".format(minutes, seconds))
    # Schedule the next update
    if time_in_seconds > 0:
        window.after(1000, update_timer, time_in_seconds-1)

# Define a function to start the timer
def start_timer():
    # Get the time from the entry box
    time_str = time_entry.get()
    # Check if the time is a valid integer
    try:
        time_in_seconds = int(time_str) * 60
        # Update the timer label
        update_timer(time_in_seconds)
        # Disable the entry box and start button
        time_entry.config(state="disabled")
        start_button.config(state="disabled")
    except ValueError:
        pass

# Create an entry box for the time input
time_entry = tk.Entry(canvas, font=("Helvetica", 24), width=10)
time_entry.pack(padx=0.5, pady=0.5)
time_entry.focus()

# Create a start button to start the timer
start_button = tk.Button(canvas, text="Start", font=("Helvetica", 24), command=start_timer)
start_button.pack(padx=0.5, pady=0.5)

# Run the GUI loop
window.mainloop()