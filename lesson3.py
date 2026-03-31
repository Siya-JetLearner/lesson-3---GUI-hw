import tkinter as tk
from tkinter import ttk
import time

class SoftwareUpdater:
    def __init__(self, root):
        self.root = root
        self.root.title("System Updater")

        self.label = tk.Label(root, text="Downloading Updates...")
        self.label.pack(pady=10)

        self.progress = ttk.Progressbar(root, orient="horizontal", length=300, mode="determinate")
        self.progress.pack(pady=10)

        self.button = tk.Button(root, text="Start Download", command=self.start_download)
        self.button.pack(pady=10)

    def start_download(self):
        self.progress['value'] = 0
        self.root.update_idletasks()
        for i in range(101):
            time.sleep(0.05) 
            self.progress['value'] = i
            self.root.update_idletasks()

if __name__ == "__main__":
    root = tk.Tk()
    app = SoftwareUpdater(root)
    root.mainloop()
