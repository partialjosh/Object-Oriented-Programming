# Magic Method adalah keyword function yang sudah disediakan oleh python (ditandai menggunakan "__x__")

class Buah:
    def __init__(self,nama,jumlah):
        self.nama = nama
        self.jumlah = jumlah

    def __repr__(self):
        return f"Debuf (repr) = Buah ini adalah buah {self.nama} dengan jumlah = {self.jumlah}"
    
    def __str__(self):
        return f"Fixed (str) = Buah ini adalah buah {self.nama} dengan jumlah = {self.jumlah}"
    
    def __add__(self,objek):
        return f"Jumlah pertambahan (add) = {self.jumlah + objek.jumlah}"
    
    @property
    def __dict__(self):
        return f"DICTIONARY\nNama buah = {self.nama}\nJumlah = {self.jumlah}"
    # Tanpa @property: kamu harus memanggilnya sebagai method biasa → obj.__dict__().

buah_1 = Buah("Mangga", 10)
buah_2 = Buah("Pisang", 20)


# Fungsi dari def __init__
print(f"Buah {buah_1.nama} berjumlah {buah_1.jumlah}")
print('\n')

# Fungsi dari __repr__  & __str__ (Mengubah output dari print objek)
print(buah_1)
print(repr(buah_1))
print(buah_1)
# def __str__ akan menimpa __repr__ (fungsi nya sama, namun __str__ biasa nya digunakan jika program sudah final)
print('\n')

print(buah_1 + buah_2)
print('\n')

print(buah_1.__dict__)
