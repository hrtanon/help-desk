import sqlite3
from uzivatel import Uzivatel
from modules.task import Task


class Databaze():
    def __init__(self, db_name="helpdesk.db"):
        self.db_name=db_name
        self.vytvor_tabulky()
    
    def _pripoj(self):
        """Otevře spojení s databází, zapne cizí klíče a nastaví přístup přes názvy sloupců."""
        conn = sqlite3.connect(self.db_name)
        conn.execute("PRAGMA foreign_keys = ON;")
        conn.row_factory = sqlite3.Row
        return conn
        
    def vytvor_tabulky(self):
        with self._pripoj() as conn:
            conn.execute("""
                CREATE TABLE IF NOT EXISTS uzivatele (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    jmeno TEXT NOT NULL,
                    prijmeni TEXT NOT NULL,
                    heslo_hash TEXT NOT NULL,
                    role TEXT NOT NULL DEFAULT 'zakaznik'
                )
            """)
            
            conn.execute(""" 
                CREATE TABLE IF NOT EXISTS tickety(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    title TEXT NOT NULL,
                    popis TEXT NOT NULL,
                    zadavatel_id INTEGER NOT NULL,
                    stav TEXT NOT NULL DEFAULT 'zalozen',
                    technik_id INTEGER,
                    
                    FOREIGN KEY (zadavatel_id) REFERENCES uzivatele(id),
                    FOREIGN KEY (technik_id) REFERENCES uzivatele(id)
                    )
                """)
            
            conn.execute("""
                CREATE TABLE IF NOT EXISTS komentare(
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    task_id INTEGER NOT NULL,
                    komentar TEXT NOT NULL,
                    autor_id INTEGER NOT NULL,
                    vytvoreno TEXT DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (task_id) REFERENCES tickety(id) ON DELETE CASCADE,
                    FOREIGN KEY (autor_id) REFERENCES uzivatele(id)
                    )
                """)
        
    def uloz_uzivatele(self,uzivatel):
        with self._pripoj() as conn:
            cursor = conn.cursor()
            cursor.execute(
                """
                INSERT INTO uzivatele (jmeno, prijmeni, heslo_hash, role), 
                VALUES (?, ?, ?, ?)
                """
                (uzivatel.jmeno, uzivatel.prijmeni, uzivatel.heslo, uzivatel.role)
            )
            uzivatel.id = cursor.lastrowid
            return uzivatel
    
    
    def najdi_uzivatele(self,jmeno,prijmeni):
        with self._pripoj() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                    SELECT * FROM uzivatele WHERE jmeno = ? AND prijmeni = ?,
                    """
                    (jmeno, prijmeni)
                    )
            radek= cursor.fetchone()
            
            if radek==None:
                return  None
            else:
                return Uzivatel(
                    radek["jmeno"],
                    radek["prijmeni"],
                    radek["heslo_hash"],
                    radek["role"],
                    id=radek["id"],
                    zaheshovane=True
                        )
    
    
    
    
    def uloz_task(self, task, zadavatel_id):
        with self._pripoj() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO tickety (title, popis, zadavatel_id, stav ,technik_id )
                VALUES (?, ?, ?, ?, ?)
                """,
                (task.title,task.popis,zadavatel_id,task.stav,task.technik)
                )
            task.id = cursor.lastrowid
            return task
    
    
    def nacti_vsechny_tasky(self):
        with self._pripoj() as conn:
                cursor = conn.cursor()
                cursor.execute("""
                    SELECT * FROM tickety
                    """
                    )
                radky = cursor.fetchall()

                tasky = []
                for radek in radky:
                    ukol = Task(
                        radek["id"],
                        radek["title"],
                        radek["popis"],
                        radek["zadavatel_id"],
                        radek["stav"],
                        radek["technik_id"]
                        )
                    tasky.append(ukol)
                return tasky
    
    def najdi_task_dle_id(self, task_id):
        with self._pripoj() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                SELECT * FROM tickety WHERE id=?
                """,
                (task_id,)
                )
            radek= cursor.fetchone()
            if radek==None:
                return  None
            else:
                return Task(
                        radek["id"],
                        radek["title"],
                        radek["popis"],
                        radek["zadavatel_id"],
                        radek["stav"],
                        radek["technik_id"]
                        )
            
    
    
    def uptade_task(self,task):
        with self._pripoj() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                UPDATE tickety SET title = ?, popis = ?, stav = ?, technik_id = ? WHERE id = ?,
                """,
                (task.title, task.popis, task.stav, task.technik, task.id)
            )
    
    
    def smaz_task(self, task_id):
        with self._pripoj() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                DELETE FROM tickety WHERE id = ?
                """,
                (task_id,)
            )
            return cursor.rowcount > 0
    
    
    def pridej_komentar(self, task_id, autor_id, komentar):
        with self._pripoj() as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO komentare (task_id, autor_id, komentar)
                VALUES (?, ?, ?)
                """,
                (task_id, autor_id, komentar)
            )



if __name__ == "__main__":
    db = Databaze()
    