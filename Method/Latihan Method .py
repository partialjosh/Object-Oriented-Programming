class Mahasiswa():
    jumlah = 0
    daftarmahasiswa = []

    def __init__(self, nama, jurusan):
        self.nama = nama
        self.jurusan = jurusan
        Mahasiswa.jumlah += 1
        Mahasiswa.daftarmahasiswa.append(nama) # Menambahkan nama murid kedalam daftarmahasiswa (static variable (list))

    # Method untuk menampilkan info
    def info(self):
        print(f"Nama Mahasiswa = {self.nama}, - Jurusan = {self.jurusan}")

    # Method yang memengaruhi semua objek
    def ganti_jurusan(self,x):
        jurusan_lama = self.jurusan # Menginisialisasi jurusan sebelum diganti ke variabel "jurusan_lama"
        self.jurusan = x # Untuk mengganti jurusan sebelumnya dengan jurusan baru (menginsialisasi jurusan baru ke jurusan baru)
        print(f"Jurusan berhasil diganti! [{jurusan_lama} -> {self.jurusan}]")
        print("="*20)

    # Method static untuk menampilkan semua mahasiswa @staticmethod
    def daftar_seluruh():
        print(f"Daftar nama mahasiswa = {Mahasiswa.daftarmahasiswa}")

m1 = Mahasiswa("Josh", "Informatika")

Mahasiswa.info(m1) # Kalau mau panggil method info, harus menggunakan Mahasiswa.info, karena method info melekat pada class Mahasiswa
m1.info() # Atau bisa langsung dengan m1.info() karena variable m1 telah melekat dengan class Mahasiswa

m1.ganti_jurusan("Hukum") # Ganti jurusan

m2 = Mahasiswa("Ilham", "Hukum")
Mahasiswa.daftar_seluruh() # Karena merupakan @staticmethod, maka cara manggil fungsi nya menggunakan "Nama Class".fungsi()