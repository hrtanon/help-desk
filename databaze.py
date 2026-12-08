import sqlite3



class Databaze():
    def __init__(self, db_name="helpdesk.db"):
        self.vytvor_tabulky()
    def vytvor_tabulky():
        pass

    def _pripoj(self):
        sqlite3.connect(self.db_name)
        PRAGMA foreign_keys = ON
        