from tkinter import *
from time import strftime

root = Tk()
root.title("Digital Clock")
root.geometry("500x200")
root.config(bg="black")
root.resizable(False, False)

def update_time():
    current_time = strftime("%I:%M:%S %p")
    clock_label.config(text=current_time)
    clock_label.after(1000, update_time)


clock_label = Label(
    root,
    font=("Arial", 50, "bold"),
    background="black",
    foreground="cyan"
)

clock_label.pack(expand=True)

update_time() #function call

root.mainloop()