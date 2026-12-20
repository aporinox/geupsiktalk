import sqlite3

class SQLImageDBapi:

    def __init__(self, file):
        self.file = file
        self.conn = sqlite3.connect(self.file, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self.create()

    def create(self):
        CREATE_SQL = """
            CREATE TABLE IF NOT EXISTS URLs(
                internal_id integer primary key autoincrement,
                menu text not null,
                link text not null
            );"""
        self.cursor.execute(CREATE_SQL)
    
    def insert(self, data):
        INSERT_SQL = 'INSERT INTO URLs(menu,link) VALUES (?,?);'
        #data =
        # ('건파래밥','https://~~')
        self.cursor.execute(INSERT_SQL,data)
        self.conn.commit()

    def update(self, data):
        UPDATE_SQL = 'UPDATE URLs' + ' set link = "' + str(data[1]) + '" WHERE menu="'+ data[0]+ '";'
        self.cursor.execute(UPDATE_SQL)
        self.conn.commit()

    def getURL(self, menu):
        self.cursor.execute('SELECT * FROM URLs WHERE menu="' +menu + '";')
        data = self.cursor.fetchone()
        if not data == None:
            return data[2]
        else:
            return ""
    
    def isExist(self, menu):
        self.cursor.execute('SELECT * FROM URLs WHERE menu="' +menu + '";')
        data = self.cursor.fetchone()
        if str(type(data)) == "<class 'tuple'>":
            value = True
        if str(type(data)) == "<class 'NoneType'>":
            value = False
        return value

    def close(self):
        self.conn.close()