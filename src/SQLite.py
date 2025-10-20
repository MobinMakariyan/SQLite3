import sqlite3

class db_:
    def __init__(self, path):
        self.con = sqlite3.connect(path)
        self.cur = self.con.cursor()

    def create_table(self):
        self.cur.execute("CREATE TABLE IF NOT EXISTS employees(id INTEGER PRIMARY KEY, name TEXT, salary REAL, department TEXT, position TEXT, hiredate TEXT)")
        self.con.commit()

    def insert_data(self, entiries):
        self.cur.execute("INSERT INTO employees VALUES(?,?,?,?,?,?)", entiries)
        self.con.commit()

    def insert_many_data(self, entiries):
        self.cur.executemany("INSERT INTO employees VALUES(?,?,?,?,?,?)", entiries)
        self.con.commit()

    def update_data(self, key_, value_, id_):
        self.cur.execute(f"UPDATE employees SET {key_} = '{value_}' WHERE id = {id_}")
        self.con.commit()

    def select_data(self):
        self.cur.execute("SELECT name, salary FROM employees WHERE salary > 600") #we can use * to return all & no mention where...
        return self.cur.fetchall() #we can use fetchone()

    def close(self):
        self.con.close()

if __name__ == '__main__':
    
    db = db_('my_database.db')
    #db.create_table()
    #entiries = (3, 'Ahoora', 600, 'IT', 'Designer', '2025-06-08')
    #db.insert_data(entiries)
    #entiries2 = [(4, 'Mobin', 1200.0, 'IT', 'Programmer', '2025-06-08'), (5, 'Tannaz', 1500.0, 'IT', 'Designer', '2025-06-08'), (6, 'Sina', 600.0, 'IT', 'Designer', '2025-06-08')]
    #db.insert_many_data(entiries2)
    #db.update_data('name', 'Sina', 3)
    #resualt = db.select_data()
    #print(resualt)
    db.close()
