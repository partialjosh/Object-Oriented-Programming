def intro():
    print(f"{"="*15} LAYANAN BANK ONLINE {"="*15}")

def outro():
    print(f"{"="*50} {"\n"}")

def intropro():
    print(f"{"="*15} BANK ACCOUNT 1 {"="*15} {"\n"} '1' == DEPOSIT {"\n"} '2' == WITHDRAW {"\n"} '3' == TRANSFER {"\n"} {"="*45}")

def server_bank():
    print(f"Jumlah Akun Bank yang Terdaftar = {BankAcc.jumlahakun}")

class BankAcc:
    jumlahakun = 0
    jumlahsaldo = 0

    def __init__(self,user,saldo):
        self._user = user
        self.__saldo = saldo
        BankAcc.jumlahakun += 1
        BankAcc.jumlahsaldo += saldo

    @classmethod # decorator di python (method untuk berfungsi di level class bukan objek) > encapsulasi class
    def total_uang(cls): # getter (mengembalikan nilai menggunakan return)
        return cls.jumlahsaldo
    
    def deposit(self,saldo_dp): # Setter => method untuk mengubah data dengan aturan tertentu
        if saldo_dp >= 0:
            self.__saldo += saldo_dp
            print(f"Saldo anda bertambah + {saldo_dp} | Saldo anda sekarang = {self.__saldo}")
        else:
            print("Minimum Deposit adalah 0!")

    def withdraw(self,saldo_wd): # Setter untuk withdraw => agar ada aturan khusus untuk mengubah isi saldo
        if saldo_wd >= 0:
            if self.__saldo > saldo_wd:
                self.__saldo -= saldo_wd
                print(self.__saldo)
            else:
                print(f"Saldo anda kurang! Anda membutuhkan saldo sebesar {abs(self.__saldo - saldo_wd)}")
        else: 
            print("Minimum Withdraw adalah 0!")
    
    def info(self):
        print(f"Username Account Bank = {self._user}")
        print(f"Saldo Aktif           = {self.__saldo}")

    def transfer(self,user2,saldo_tf):
        if self.__saldo > saldo_tf:
            user2.__saldo += saldo_tf
            print("Saldo berhasil ditransferkan")
        else:
            print(f"Saldo anda tidak mencukupi untuk transfer! {self.__saldo - saldo_tf}")

b1 = BankAcc("Josh", 100)
b2 = BankAcc("Kolin", 150)

intro()
b1.deposit(100) # Function untuk menambahkan saldo

intro()
b1.withdraw(10000) # Function untuk menarik / withdraw saldo (tapi karena tidak cukup, maka tidak bisa)

intro()
b1.info() # Function untuk menampilkan username dan saldo

intro()
b1.transfer(b2,10000) # Function untuk transfer


BankAcc.total_uang()

server_bank()
intropro()
inputuser = int(input("Ketik Angka untuk Membuka Program = "))

if inputuser == 1:
    inputdepo = int(input("Masukkan Jumlah Uang Deposit = "))
    b1.deposit(inputdepo)
elif inputuser == 2:
    inputwd = int(input("Masukkan Jumlah Uang untuk DItarik / Withdraw = "))
    b1.withdraw(inputwd)
elif inputuser == 3:
    input_tf1 = input("Nama User Rekening = ")
    input_tf2 = int(input("Nama Jumlah Nominal Uang = "))
    b1.transfer(input_tf1, input_tf2)
