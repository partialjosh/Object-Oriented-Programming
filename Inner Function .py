def josh(nama, umur, tanggal):
    print(f"Nama = {nama}")
    print(f"Umur = {umur}")

    def tampil_tanggal():
        print(f"Tanggal lahir = {tanggal}")

    # inner function hanya bisa dipanggil di sini
    tampil_tanggal()

josh("Josh", 18, 14)