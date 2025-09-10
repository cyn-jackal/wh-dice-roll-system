import tkinter as tk
import random
from src.dice_logic import roll_dice,filter_dice,cal_chance_single

# --- Function to handle the button click and update the GUI ---
def update_gui():
    """Reads the input, calls the logic function, and updates the label."""
    try:
        # Get the number of dice from the input box
        num_dice = int(num_dice_entry.get())

        num_plus = int(num_plus_entry.get())

        # Call the logic function with the user's input
        rolls = roll_dice(num_dice)
        fillterd_rolls = filter_dice(rolls,num_plus)
        chance_percen = cal_chance_single(num_dice,num_plus)
        
        # Display the results
        result_label.config(text=f"Rolls: {rolls}")
        filltered_label.config(text=f"Dices you get!: {fillterd_rolls}")
        chance_label.config(text=f"Chance per dice:{chance_percen:.2f} %")
    except ValueError:
        # Handle cases where the input is not a valid number
        result_label.config(text="Please enter a number!")
        filltered_label.config(text="Please enter a number!")

# --- Set up the main window ---
window = tk.Tk()
window.title("Dice Roller")
window.geometry("400x350")  # Set the window size

# Label for instructions
instruction_label = tk.Label(window, text="Enter number of d6 dices:")
instruction_label.pack(pady=(10, 0))

# Input box (Entry widget)
num_dice_entry = tk.Entry(window, width=5)
num_dice_entry.insert(0, "3")  # Insert a default value of '1'
num_dice_entry.pack()

# Label for instructions
condition_label = tk.Label(window, text="At what plus?:")
condition_label.pack(pady=(10, 0))

# Create a Frame to hold the buttons
button_frame = tk.Frame(window)
button_frame.pack(side=tk.TOP) # Pack the frame to the top

# Input box (Entry widget)
num_plus_entry = tk.Entry(window, width=5)
num_plus_entry.insert(0, "4")  # Insert a default value of '1'
num_plus_entry.pack(pady=10)

# Button to trigger the roll
roll_button = tk.Button(window, text="Roll Dice", command=update_gui)
roll_button.pack()
# Button to trigger the roll
roll_button = tk.Button(window, text="Roll Dice", command=update_gui)
roll_button.pack()


# --- Create and place widgets ---
# Label to show the result
filltered_label = tk.Label(window, text="^-^", font=("Helvetica", 24))
filltered_label.pack(pady=10)  # Add padding for spacing

# Label to show the result
chance_label = tk.Label(window, text="%", font=("Helvetica", 24))
chance_label.pack(pady=10)  # Add padding for spacing

# Label to show the result
result_label = tk.Label(window, text="Roll the dice!", font=("Helvetica", 24),wraplength=200)
result_label.pack(pady=10, fill='both')  # Add padding for spacing





# --- Run the application ---
window.mainloop()