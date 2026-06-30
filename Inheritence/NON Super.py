class Hero:
    def __init__(self, nama, darah):
        self.nama = nama
        self.darah = darah

class Hero_Tank(Hero):
    def __init__(self, nama):
        self.tipe = "Tank"   # tidak panggil induk

class Hero_Ass(Hero):
    def __init__(self, nama):
        self.tipe = "Assasin"
        super().__init__(nama, 100) # super().__init__() harus mengisi semua parameter yang diminta oleh induk


h1 = Hero_Tank("Josh")
print(h1.__dict__)
print(Hero_Tank("Josh").__dict__)
# Atribut nama dan darah dari induk hilang, karena constructor induk tidak pernah dipanggil.


# Tujuan utama: memanggil constructor dari superclass agar atribut dasar yang ada di induk tetap terbentuk di objek subclass.
# Tanpa super().__init__(), subclass hanya menjalankan constructor miliknya sendiri, sehingga atribut dari induk bisa hilang.

h2 = Hero_Ass("Miyasi")
print(h2.__dict__)
# Atribut dari induk (nama, darah) tetap ada, ditambah atribut baru dari subclass (tipe).
