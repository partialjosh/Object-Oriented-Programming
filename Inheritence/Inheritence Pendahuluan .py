class Mahasiswa:                    # Super class
    def __init__(self,nama,semester): # Semua atribut dalam class ini dapat diturunkan ke sub class bawahnya
        self.nama = nama
        self.semester = semester

class Mahasiswa_prestasi(Mahasiswa): # Sub class / child class
    pass

class Mahasiswa_problematik(Mahasiswa): # Sub class
    pass

m1 = Mahasiswa("Josh",12)
m2 = Mahasiswa_prestasi("Agung",8)
m3 = Mahasiswa_problematik("Azka",6)



print(m2.nama)
print(m2.__dict__)

print(m3.__dict__)