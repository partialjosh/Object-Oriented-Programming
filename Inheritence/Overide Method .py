# Overide method = method dimana sub class menggantikan / menulis ulang method yang ada di super class dengan versi nya sendiri

class Hero:
    def __init__(self,nama,darah):
        self.nama = nama
        self.darah = darah

    def Info(self):   # Method Info di versi super class
        print("Method 'Info' di Super class Hero")
        print(f"Nama hero anda adalah {self.nama} \n Darah = {self.darah}")


class Hero_Tank(Hero):
    def __init__(self,nama):
        Hero.__init__(self,nama,100) # Memanggil super class nya dan juga method nya

    def Info(self):   # Method Info di versi sub class tank
        print("Method 'Info' di Sub class Tank")
        print(f"Nama hero anda adalah {self.nama} \n Tipe = Tank \n Darah = {self.darah}")

class Hero_Ass(Hero):
    def __init__(self,nama): 
        super().__init__(nama,50)    

    def Info(self):   # Method Info di versi sub class ass
        print("Method 'Info' di Sub class Ass")
        print(f"Nama hero anda adalah {self.nama} \n Tipe = Ass \n Darah ={self.darah}")


h1 = Hero_Tank("Josh")  
h2 = Hero_Ass("Mafmud")  
h3 = Hero("Ilham",10000)  


h1.Info() # Method Info di sub class Tank
print("\n")
h2.Info() # Method Info di sub class Ass
print("\n")
h3.Info() # Method Info di super class Hero (original)