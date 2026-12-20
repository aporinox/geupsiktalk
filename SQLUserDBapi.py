import sqlite3

class SQLUserDBapi:

    def __init__(self, file):
        self.file = file
        self.conn = sqlite3.connect(self.file, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self.create()

    def create(self):
        CREATE_SQL = """
            CREATE TABLE IF NOT EXISTS Users(
                internal_id integer primary key autoincrement,
                userid text not null,
                code1 text,
                code2 text, 
                grade integer,
                classn integer
            );"""
        self.cursor.execute(CREATE_SQL)
    
    def insert(self, data):
        INSERT_SQL = 'INSERT INTO Users(userid,code1,code2,grade,classn) VALUES (?,?,?,?,?);'
        #data =
        # ('<kakao_user_id>', '<office_code>', '<school_code>', 1, 1)
        self.cursor.execute(INSERT_SQL,data)
        self.conn.commit()

    def update(self, data):
        UPDATE_SQL = 'UPDATE Users' + ' set code1 = "' + str(data[1]) + '", code2 = "' + str(data[2]) + '", grade = "' + str(data[3]) + '", classn = "' + str(data[4]) + '" WHERE userid="'+ data[0]+ '";'
        self.cursor.execute(UPDATE_SQL)
        self.conn.commit()

    def delete(self, userid): 
        DELETE_SQL = 'DELETE FROM Users WHERE userid="' + userid + '";'
        self.cursor.execute(DELETE_SQL)
        self.conn.commit()

    def select(self, userid):
        self.cursor.execute('SELECT * FROM Users WHERE userid="' +userid + '";')
        return self.cursor.fetchone() ##tuple
    
    def isExist(self, userid):
        self.cursor.execute('SELECT * FROM Users WHERE userid="' +userid + '";')
        data = self.cursor.fetchone()
        if str(type(data)) == "<class 'tuple'>":
            value = True
        if str(type(data)) == "<class 'NoneType'>":
            value = False
        return value

    def returnAll(self):
        self.cursor.execute('SELECT * FROM Users')
        return self.cursor.fetchall()

    def close(self):
        self.conn.close()