# Pubbic Variable = Objek yang atributnya dapat diakses oleh user                  (darah, stamina)
# Private Variable = Objek yang atributnya tidak dapat diakses oleh user / di hide (experience hero)

def intro(nama):
    print(f"{"="*5} {nama} {"="*5}")

def outro():
    print(f"{"="*50} {"\n"}")

class Hero: 
    def __init__(self,nama,health): 
        self.nama = nama
        self.health = health

        # Private instance variable:
        self.__tertutup =  "private" # Menggunakan underscore 2x (__) => Private

        # Protected instance variable:
        self._terkunci = "protected" # Menggunakan underscore 1x (__) => Protected

h1 = Hero("Josh", 1000)
print(h1.__dict__) # Atribut Nama dan Darah dapat dilihat / diakses
print(h1.health) # Atribut Darah dapat dilihat / diakses


intro("Private Instance Variable")
# Private instance variable 
print(h1.__dict__)
h1.__tertutup = "testing"  # Kita tidak dapat mengakses / mengganti nilai variable (malah membuat variable baru)
print(h1.__tertutup)       # Kita malah mengakses varible __tertutup baru, bukan yang lama 
print(h1.__dict__)         # Kita gabisa akses private variable
outro()



intro("Protected Instance Variable")
# Protected instance variable
print(f"Nilai awal _terkunci = {h1._terkunci}")
h1._terkunci = "ganti kunci"
print(h1.__dict__)
print(f"Nilai baru _terkunci = {h1._terkunci}")
outro()
