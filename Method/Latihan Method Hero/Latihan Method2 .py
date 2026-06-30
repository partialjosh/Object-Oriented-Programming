class Hero:
    jumlah = 0

    def __init__(self,nama,darah,damage):
        self.nama = nama
        self.darah = darah
        self.damage = damage
        Hero.jumlah += 1

    def serang(self, lawan): #Self untuk object h1 dan lawan untuk object h2
        darahawal = lawan.darah # Untuk menginisialisasi darah awal h2 ke variabel darahawal
        darahsetelah = lawan.darah - self.damage # Untuk menginisialisasi darah setelah diserang ke variabel darahsetelah
        print("="*15)
        print(f"> {self.nama} menghasilkan Damage sebesar {self.damage} kepada {lawan.nama}")
        print(f">> Darah {lawan.nama} berkurang sebesar {self.damage}")
        print(f">>> Darah {lawan.nama} menjadi {darahsetelah} | {darahawal} -> {darahsetelah}")
        print("="*15, "\n")

h1 = Hero("Ironman", 100, 5)
h2 = Hero("Batman", 150, 2)
h3 = Hero("Miner", 130, 8)
h4 = Hero("Fisherman", 80, 15)

# Contoh pengaplikasian:
h1.serang(h2)
h2.serang(h4)