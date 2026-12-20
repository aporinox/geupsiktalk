import sqlite3

class SQLRatingDBapi:

    def __init__(self, file):
        self.file = file
        self.conn = sqlite3.connect(self.file, check_same_thread=False)
        self.cursor = self.conn.cursor()
        self.create()

    def create(self):
        CREATE_SQL = """
            CREATE TABLE IF NOT EXISTS Ratings(
                internal_id integer primary key autoincrement,
                menu text not null,
                rate integer not null,
                userid text not null, 
                date integer not null
            );"""
        self.cursor.execute(CREATE_SQL)
    
    def insert(self, data):
        INSERT_SQL = 'INSERT INTO Ratings(menu,rate,userid,date) VALUES (?,?,?,?);'
        #data =
        # ('건파래밥','4', '<kakao_user_id>', 20220119)
        self.cursor.execute(INSERT_SQL,data)
        self.conn.commit()

    def mean_rating(self, menu):
        self.cursor.execute('SELECT * FROM Ratings WHERE menu="' +menu + '";')
        data = self.cursor.fetchall()
        mean_rate = 0.0
        if len(data) > 0:
            for rating in data:
                mean_rate+=rating[2]
            mean_rate /= len(data)
        return round(mean_rate, 1)
    
    def isExist(self, userid, menu, date):
        self.cursor.execute('SELECT * FROM Ratings WHERE userid="' +userid + '"AND menu="'+menu+ '"AND date="' + date + '";')
        data = self.cursor.fetchone()
        if str(type(data)) == "<class 'tuple'>":
            value = True
        if str(type(data)) == "<class 'NoneType'>":
            value = False
        return value

    def close(self):
        self.conn.close()