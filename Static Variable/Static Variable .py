# Static Variable & Instance Variable
class Siswa:
    # Static variable (class variable)
    sekolah = "SMA Negeri 1"

    def __init__(self, nama):
        # Instance variable
        self.nama = nama

# Membuat dua objek
siswa1 = Siswa("Josh")
siswa2 = Siswa("Nathan")

print(siswa1.nama)       # Josh (instance variable)
print(siswa2.nama)       # Nathan (instance variable)

print(f"AsaL Sekolah = {siswa1.sekolah}, Nama = {siswa1.nama}")    # SMA Negeri 1 (static variable) & "Josh" (instance variable)
print(siswa2.sekolah)    # SMA Negeri 1 (static variable)

# Ubah static variable lewat kelas
Siswa.sekolah = "SMA Negeri 2"

print(f"AsaL Sekolah = {siswa2.sekolah}, Nama = {siswa2.nama}")    # SMA Negeri 2 (static variable) & "Nathan" (instance variable)
print(siswa2.sekolah)    # SMA Negeri 2

print("="*20, "Contoh Lain")
class Murid:
    Jumlah_murid = 0

    def __init__(self,nama):
        self.nama = nama
        Murid.Jumlah_murid += 1

murid1 = Murid("Josh")
murid2= Murid("Nathaniel")
print(f"Jumlah murid = {Murid.Jumlah_murid}") 
murid3= Murid("Ilham")
murid4= Murid("Nelson")

print(f"Jumlah murid = {Murid.Jumlah_murid}")
