import tkinter as tk
from tkinter import ttk
import configurations as config

class ScrollableFrame(ttk.Frame):
    def __init__(self, root):
        super().__init__(root)
        
        self.canvas = tk.Canvas(self, bg = config.color2)
        self.scrollbar = ttk.Scrollbar(self, orient = "vertical", command = self.canvas.yview)

        self._scrollable_frame = ttk.Frame(self.canvas)
        self._scrollable_frame.bind("<Configure>", lambda _: self.canvas.configure(scrollregion=self.canvas.bbox("all")))

        self.window = self.canvas.create_window((0, 0), window=self._scrollable_frame, anchor="nw")
        
        self.canvas.bind('<Configure>', lambda e: self.canvas.itemconfigure(self.window, width=e.width))
        self.canvas.configure(yscrollcommand = self.scrollbar.set)

        self.canvas.pack(side = "left", fill = "both", expand=True)
        self.scrollbar.pack(side = "right", fill = "y")

    @property
    def scrollable_frame(self):
        return self._scrollable_frame
    
class DropBox():
    def __init__(self, root, placeholder : str, options : list | tuple, select_func = None):
        self.dropdown = ttk.Combobox(root, values=options, state="readonly")
        self.dropdown.set(placeholder)
        self.dropdown.pack(pady=20)
        
        self.func = select_func

        self.dropdown.bind("<<ComboboxSelected>>", self.on_select)

    def on_select(self, _):
        val = self.dropdown.get()

        if self.func:
            self.func(val)

    @property
    def selected(self):
        return self.dropdown.get()