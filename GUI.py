# GUI.py
import tkinter as tk
from tkinter import ttk
import configurations as config
from widgets import *

class GUI:
    def __init__(self, info : list):
        self.root = tk.Tk()
        self.root.title("books")
        self.root.geometry("800x600")
        self.root.configure(background = config.color1)

        self.info = info

        authors = set(info[i][1] for i in range(len(info)) if info[i][1] != None)
        authors = sorted(list(authors))

        self.dropbox = DropBox(self.root, "Select an author", options = authors, select_func = self.show_books)

        self.scroll_frame = ScrollableFrame(self.root)
        self.scroll_frame.pack(fill = "both", expand = True)

        self.root.mainloop()

    def show_books(self, selected_author):
        for widget in self.scroll_frame.scrollable_frame.winfo_children():
            widget.destroy()

        for book in self.info:
            author = book[1]

            if author == self.dropbox.selected:
                book_label = ttk.Label(self.scroll_frame.scrollable_frame, text = self.format_book(book), anchor = "center", background = config.color3)
                book_label.pack(fill = "x", expand = True)

    def format_book(self, info : tuple):
        title = info[0]
        genre = info[2]
        subgenre = info[3]
        publisher = info[5]

        title = " ".join(title.split(",")[::-1])
        title = title[1:] if title[0] == " " else title

        return f"Book: [{title}] Genre: {genre}, Subgenre: {subgenre}, Publisher: {publisher}"