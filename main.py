import sqlite3
import pandas as pd
from GUI import GUI

class Main():
    def __init__(self):
        self.connection = sqlite3.connect("library.db")
        self.cursor = self.connection.cursor()

        self.create_tables()
        self.cursor.execute("SELECT * FROM book")

        info = self.cursor.fetchall()

        self.gui = GUI(info)

        self.connection.close()

    def create_tables(self):
        self.cursor.execute("""CREATE TABLE IF NOT EXISTS book(
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            title TEXT NOT NULL,
                            author TEXT NOT NULL,
                            genre TEXT NOT NULL,
                            subgenre TEXT NOT NULL,
                            height INTEGER,
                            publisher TEXT NOT NULL
                            )
                        """)
        
        df = pd.read_csv("books_new.csv")
        df.to_sql("book", con = self.connection, if_exists = "replace", index = False)

if __name__ == "__main__":
    program = Main()