class Hero:
    def __init__(self,nama,darah):
        self.nama = nama
        self.darah = darah

    def Show(self):
        print("Nama hero anda adalah {} dan darah nya {}".format(self.nama,self.darah))



class Hero_Tank(Hero):
    def __init__(self,nama):
        Hero.__init__(self,nama,100) # Memanggil super class nya dan juga method nya
        # Supaya atribut nama dan darah dari induk tetap terisi.

class Hero_Ass(Hero):
    def __init__(self,nama):         # Parameter nya hanya "self","nama" karena "darah" nya sudah ditetapkan
        super().__init__(nama,50)    # Memanggil super class lebih fleksibel dan method nya
        # Supaya atribut nama dan darah dari induk tetap terisi.


# Lebih aman menggunakan super().__init__(nama,x)

h1 = Hero_Tank("Josh")  
print(h1.__dict__)        # Hasil darah nya otomatis 100 karena sudah disetting

h2 = Hero_Ass("Mafmud")  
print(h2.__dict__)        # Hasil darah nya otomatis 50 karena sudah disetting

h3 = Hero("Ilham",10000)  
print(h3.__dict__)        # Hasil darahnya berbeda karena diatur mandiri

h1.Show()