class Hero():
    def __init__(self,nama,darah):
        self.nama = nama 
        self.darah = darah 


    @property
    def darahInfo(self):
        return self.darah 
    # Getter (darahInfo) = Dipanggil seperti atribut (h1.darahInfo), mengembalikan nilai darah.

    # Fungsi h1.darahUp di definisikan sebagai property dengan setter supaya bisa dipakai dengan assignment untuk menaikkan darah hero.
    @darahInfo.setter
    def darahUp(self,x):
        self.darah += x


    def healthUp(self,x):
        self.darah += x
        return self.darah
    
    def healthInfo(self):
        return self.darah
    
h1 = Hero("Josh",100)
h2 = Hero("Miya", 100)

print("=" * 50)  
print("Dengan property setter =  \n")

print(f"Darah Hero 1 sebelum di regen = {h1.darah}") 
# "h1.darah" → property utama, langsung mengakses nilai darah.(tanpa getter)

print(f"Darah Hero 1 sebelum di regen (Menggunakan property setter) = {h1.darahInfo}") 
# "h1.darahInfo" → property tambahan, getter-nya hanya mengembalikan self.darah

h1.darahUp = 1000 # Dinaikan menggunakan assaignment (=)
# Setter (darahUp) → dipanggil dengan assignment (h1.darahUp = 1000), menambah darah hero.

print(f"Darah Hero 1 sesudah di regen = {h1.darah}") 

print("=" * 50)  
print("Tanpa property setter =  \n")
print(f"Darah Hero 2 sebelum di regen = {h2.darah}")
# "h2.darah" → property utama, langsung mengakses nilai darah.(tanpa getter)

print(f"Darah Hero 2 sebelum di regen (Tidak menggunakan property getter) = {h2.healthInfo()}")
# Getter manual (healthInfo) → dipanggil dengan tanda kurung (h2.healthInfo()), mengembalikan nilai darah.

h2.healthUp(1000)
# Setter manual (healthUp) → dipanggil dengan tanda kurung (h2.healthUp(1000)), menambah darah hero.

print(f"Darah Hero 2 sesudah di regen = {h2.darah}")

