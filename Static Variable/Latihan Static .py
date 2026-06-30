class Mahasiswa:
    jumlah_mahasiswa = 0

    def __init__(self,nama,jurusan):
        self.nama = nama
        self.jurusan = jurusan
        Mahasiswa.jumlah_mahasiswa += 1

    def info(self):
        print(f"Nama = {self.nama}, Jurusan = {self.jurusan}")

mahasiswa1 = Mahasiswa("Josh", "Hukum")
mahasiswa2 = Mahasiswa("Satria", "Biotech")
mahasiswa3 = Mahasiswa("Ilham", "Farmasi")


mahasiswa1.info()