class Mahasiswa:
    jumlah = 0

    def __init__(self,nama,jurusan,semester):
        self.nama = nama
        self.jurusan = jurusan
        self.semester = semester

    # Method tanpa argumen dan tanpa return (void)
    def info(self):
        print(f"Nama = {self.nama}, Jurusan = {self.jurusan}, Semester = {self.semester}")

    # Method dengan argumen
    def semester_up(self, tambahan):
        self.semester += tambahan
        print(f"Semester sekarang = {self.semester} -> Nama = {self.nama}")


m1 = Mahasiswa("Josh", "Akutansi", 2)
m2 = Mahasiswa("Josh", "Hukum", 3)

m1.info() # Nama = Josh, Jurusan = Akutansi, Semester = 2

m1.semester_up(5) # Semester sekarang = 7 -> Nama = Josh (karena semester telah ditambah 5)