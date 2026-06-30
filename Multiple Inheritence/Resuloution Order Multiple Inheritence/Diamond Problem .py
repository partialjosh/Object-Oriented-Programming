class A():
    def say(self):
        print("Ini adalah method panggilan dari class A!")

class B(A):
    def say(self):
        print("Ini adalah method panggilan dari class B!")

class C(A):
    def say(self):
        print("Ini adalah method panggilan dari class C!")

class D(B,C):
    pass

panggil = D()
panggil.say()
# Program akan mengambil parameter pertama di class "D" yaitu "B"
# Jika di class D terdapat fungsi yang sama, maka program akan menjalankan fungsi di kelas "D"

print("Susunan eksekusi program dengan fungsi yang sama")
print(help(D))