class A():

    def method_A(self):
        print("Ini adalah fungsi kelas A")

class B():

    def method_B(self):
        print("Ini adalah fungsi kelas B")

class C(A):
    pass

# Multiple Inheritence
class D(A,B):
    pass

objek_1 = C() # 1 Superclass di 1 Subclass
objek_1.method_A()


objek_2 = D() # 2 Superclass di 1 Subclass
objek_1.method_A()
objek_2.method_B()
# Bisa mengakses data / fungsi dari 2 Superclass