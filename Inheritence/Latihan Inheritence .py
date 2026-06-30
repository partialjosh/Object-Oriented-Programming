class Bank:
    jumlah_akun = 0 

    def __init__(self,nama,saldo):
        self._nama = nama
        self._saldo = saldo

    def info(self):
        print(f"Username akun anda {self._nama} \nSaldo Aktif = {self.__saldo}")

    def deposit(self,x):
        if x >= 1:
            print(f"Deposit anda sebesar {x} berhasil! \nSaldo anda sekarang = {self.__saldo + x} ")
        else:
            print("Minimum deposit adalah 1!")
    
    def withdraw(self,x):
        if self.__saldo >= x:
            print(f"Withdraw anda sebesar {x} berhasil! \nSaldo anda sekarang = {self.__saldo - x} ")
        else:
            print(f"Saldo anda kurang untuk withdraw saldo sebesar {x}!\nAnda butuh saldo sebesar {abs(x - self.__saldo)}")
    
    @classmethod
    def jumlahakun(cls):
        return cls.jumlah_akun
    

class Tabungan(Bank):
    def __init__(self,nama,saldo):
        super().__init__(nama,saldo)
        if self._saldo < 0:
            print(f"Saldo anda sudah {self._saldo}! Anda harus melakukan deposit!")
        else:
            print(f"Saldo anda masih cukup untuk melakukan withdraw! \nSaldo anda sebesar {self._saldo}")
    

    def withdraw(self,wd):
        biaya = wd * 0.5
        if self._saldo >= wd + biaya:
            print(f"Anda berhasil melakukan withdraw sebesar {wd} dengan biaya admin sebesar {biaya}\nSaldo anda sekarang {self._saldo - wd - biaya}")
            return self._saldo - wd - biaya
        else:
            print(f"Saldo anda tidak mencukupi untuk melakukan withdraw {abs(self._saldo - (wd - biaya))}")
        
    def deposit(self,depo):
        bunga = 1.5
        if depo >= 1:
            print(f"Saldo anda bertambah dengan bunga sebesar {bunga}\nSaldo anda menjadi {self._saldo + depo * bunga}")

class Kredit(Bank):
    def

    
        


akun1 = Tabungan("Josh",100)

akun1.deposit(5)