class Hero:
    jumlah = 0

    def __init__(self,nama, darah):
        self.__nama = nama
        self.__darah = darah
        Hero.jumlah += 1

    # Instance method > tidak butuh decorator (ditandai dengan parameter "self")
    def nama(self):          # Getter > untuk mengembalikan nama kepada user dengan method
        return self.__nama   # Menggunakan return 

    def darah(self):         # Getter > untuk mengembalikan darah kepada user dengan method
        return self.__darah  # menggunakan return
    

    def darah_up(self,darah): # Setter > untuk mengganti darah dengan aturan khusus dan dengan method
        if darah >= 0:
            self.__darah += darah
            return self.__darah # Setter harus menggunakan return agar value darah dapat di re-use
        else:
            print("Tambah darah harus diatas 1!")
    
    @classmethod              # Class method > fungsi untuk mengakses di level class bukan objek (ditandai dengan parameter cls)
    def jumlah_hero(cls):
        return cls.jumlah     # Lebih fleksibel karena cls tidak berpengaruh terhadap nama class di awwal ("Hero")
    
    @staticmethod # Static method > fungsi yang tidak memiliki parameter (ditandai dengan parameter kosong / parameter yang tidak berkaitan dengan isi class)
    def intro():
        print("Selamat datang di menu awal!")
    

# Cara penggunaannya
Hero.intro()
h1 = Hero("Asep",122)
h2 = Hero("Josh",100)
h3 = Hero("Nelson",150)

print(h1.nama()) # Haurs menggunakan print (karena return hanya mengembalikan nilai bukan mencetak)
print(h2.darah()) # Harus h1.nama() karena method darah merupakan fungsi yang ada didalam class bukan global method
print(h3.darah_up(10000)) 

# Jumlah Hero di method jumlah_hero menggunakan decarator @classmethod
print(Hero.jumlah_hero())