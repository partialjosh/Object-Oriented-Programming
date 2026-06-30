class A:
    def say(self):
        print("Ini adalah method panggilan dari class A!")

class B:
    def say(self):
        print("Ini adalah method panggilan dari class B!")

class C(A,B):
    pass

class D(B,A):
    pass

class E(B,A):
    def say(self):
        print("Ini adalah method panggilan dari class E!")


# Fungsi dengan nama yang sama akan di panggil / trigger duluan melihat posisi parameter (paling awal / akhir)
panggil = C()
panggil.say()
# Di class C, parameter "A" terpanggil terlebih dahulu

panggil = D()
panggil.say()
# Di class D, parameter "B" terpanggil terlebih dahulu

panggil = E()
panggil.say()
# Karena di class E memiliki fungsi yang sama, maka python akan trigger fungsi class "E"

print("Susunan eksekusi program dengan fungsi yang sama")
print(help(E))