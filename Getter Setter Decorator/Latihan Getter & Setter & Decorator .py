class Produk():
    jumlah_produk = 0
    jumlah_stok = 0

    def __init__(self,nama,harga,stok):
        self._nama = nama
        self.__harga = harga
        self.__stok = stok
        Produk.jumlah_produk += 1
        Produk.jumlah_stok += stok

    def nama_produk(self):
        return self._nama
    
    def harga_produk(self,harga):
        if harga >= 5:
            if harga < self.__harga:
                print(f"Produk menjadi lebih murah {self.__harga - harga}!")
                return self.__harga
            else:
                print(f"Harga produk naik {abs(harga -self.__harga)}!")
                return self.__harga
                
            self.__harga = harga
            print(f"Harga berhasil diatur menjadi {harga}!")
            return self.__harga


        else:
            print("Harga produk harus diatas 5!")
    
    def stok_produk(self,stok):
        if stok > 0:
            
            if stok < self.__stok:
                print(f"Jumlah produk berkurang {self.__stok - stok}!")
            else:
                print(f"Jumlah produk bertambah {abs(stok -self.__stok)}!")

            self.__stok = stok
            print(f"Stok berhasil diatur menjadi {stok}!")
            return self.__stok
        
        else:
            print("Jumlah produk minimal 0")
    
    # Instance Method
    def info(self):
        print(f"Nama Produk = {self._nama}     | Jumlah produk = {self.__stok}      | Harga Produk = {self.__harga}")
    
    def nama(self):
        return self._nama

    @classmethod
    def jumlahproduk(cls):
        return cls.jumlah_produk
    
    @classmethod
    def jumlahstok(cls):
        return cls.jumlah_stok

    @staticmethod
    def promo():
        print("Selamat datang di Toko Jo!")

    def diskon (self, diskon):
        return self.__harga - (diskon/100 * self.__harga)

# Pengaplikasiannya
Produk.promo()

b1 = Produk("Susu Sapi Segar Belanda", 5, 3)
b2 = Produk("Mama Lemon Segar", 9, 32)
b3 = Produk("Ikan", 5, 45)
b4 = Produk("Sabun Mandi", 1, 23)
b5 = Produk("Sop Buah", 2, 12)
b6 = Produk("Terasi", 3, 20)

b2.harga_produk(6)
print(f"Harga baru {b2.nama()} menjadi {b2.diskon(5)}")

print(f"Jumlah stok produk keseluruhan {Produk.jumlahstok()}")
print(f"Jumlah produk keseluruhan {Produk.jumlahproduk()}")