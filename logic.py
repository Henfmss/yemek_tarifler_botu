import sqlite3

DATABASE = 'yemekler.db' 

 

class DB_Manager:

    def __init__(self, database):

        self.database = database

        

    def create_tables(self):

        conn = sqlite3.connect(self.database)

        with conn:

          

            conn.execute('''CREATE TABLE IF NOT EXISTS yemekler (

                            id INTEGER PRIMARY KEY AUTOINCREMENT,

                            yemek_ismi TEXT NOT NULL,

                            tarif TEXT,

                            malzemeler TEXT

                        )''') 

            conn.commit()

 

    def __executemany(self, sql, data):

        conn = sqlite3.connect(self.database)

        with conn:

            conn.executemany(sql, data)

            conn.commit()
if __name__ == '__main__':

    manager = DB_Manager(DATABASE)

    manager.create_tables()


    

    yemek_listesi = [

        ('Menemen', 'Domates ve biberleri kavurup yumurta kırın.', 'Yumurta, Domates, Biber, Sıvı Yağ'),

        ('Mantı', 'Hamuru açıp iç harcı ekleyin ve haşlayın.', 'Un, Kıyma, Soğan, Yoğurt'),

        ('Margarita Pizza', 'Hamuru açın, üzerine domates sosu ve fesleğen sürün. Mozzarella peynirini ekleyip 200 derecede pişirin.', 'Un, Maya, Su, Domates Sosu, Mozzarella, Fesleğen')

    ]

    sql = "INSERT INTO yemekler (yemek_ismi, tarif, malzemeler) VALUES (?, ?, ?)"

    manager._DB_Manager__executemany(sql, yemek_listesi)
    print("İşlem başarıyla tamamlandı!")