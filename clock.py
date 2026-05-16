import tkinter as tk
import time

class DigitalClock:
    def __init__(self, root):
        self.root = root
        self.root.title("Digital Clock")
        self.root.geometry("400x150")
        self.root.resizable(False, False)
        self.label = tk.Label(root, font=("Arial", 48), bg="black", fg="lime")
        self.label.pack(expand=True, fill="both")
        self.update_clock()

    def update_clock(self):
        current_time = time.strftime('%H:%M:%S')
        self.label.config(text=current_time)
        self.root.after(1000, self.update_clock)

if __name__ == "__main__":
    root = tk.Tk()
    clock = DigitalClock(root)
    root.mainloop()
