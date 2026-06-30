class Hero():
    jumlah = 0

    def __init__(self,nama,darah,damage,armor):
        self.nama = nama
        self.darah = darah
        self.damage = damage
        self.armor = armor
        Hero.jumlah += 1

    def serang(self, lawan):
        print(f"{self.nama} Menyerang {lawan.nama}")
        lawan.diserang(self)

    def diserang(self,lawan):
        darahawal = self.darah
        darahsetelah = self.darah - (lawan.damage - lawan.armor)

        print("="*15, "\n")
        print(f"{self.nama} diserang oleh {lawan.nama}")
        print(f"Darah {self.nama} terkena {lawan.damage} damage penyerangan ({lawan.nama})")
        print(f"Darah {self.nama} berkurang dari {darahawal} menjadi {darahsetelah} | Dengan pengurangan armor - {lawan.armor}")
        print("="*15, "\n")

h1 = Hero("Ironman", 100, 5,2)
h2 = Hero("Batman", 150, 2,3)
h3 = Hero("Miner", 130, 8,1)
h4 = Hero("Fisherman", 80, 15, 0)

h1.serang(h2)
h1.diserang(h2)