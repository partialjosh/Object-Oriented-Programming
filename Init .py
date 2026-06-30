class siswa: # Template nya (cetakan)
    def __init__(self,x):
        # Magic keyword = __init__
        print(f"Hallo! Umur anda adalah: {x} tahun") 
        
        
siswa(10)
siswa1 = siswa(15)

class siswa: 
    def __init__(self,nama,umur,kelas): # init untuk menambahkan atribut secara langsung
        self.nama = nama # Menginisialisasi variable nama dengan self.name
        self.umur = umur 
        self.kelas = kelas

siswa1 = siswa("Josh",17,9) 

print(siswa1.nama)
print(f"{siswa1.umur} tahun")
print(siswa1.__dict__)

# Untuk gambaran self dan init
class Angka():
    def __init__(self,angka, angka2):
        self.angka = angka
        self.angka2 = angka2
        print(angka, angka2)

Angka(1,2)
