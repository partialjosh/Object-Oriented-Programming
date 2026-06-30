# Permulaan OOP (1)
class siswa: # Template nya (cetakan)
    pass

siswa1 = siswa() # Object pertama nya
siswa2 = siswa() # Object kedua nya

siswa1.nama = "Josh"
siswa1.umur = 18

siswa2.nama = "Nelson"
siswa2.umur = 19

print(siswa1) # Object
print(siswa1.__dict__) # Atribut
print(siswa1.nama) # Menampilkan nama siswa 1