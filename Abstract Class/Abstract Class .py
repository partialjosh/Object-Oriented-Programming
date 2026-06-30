from abc import ABC,abstractmethod
# abc = abstract base class 

class Button(ABC): # Abstract class = blueprint untuk sub-class nya

    @abstractmethod # Harus ada > untuk memaksa sub_class nya harus memiliki method yang sama
    def click(self):
        pass # Hanya blueprint method yang diperlukan untuk sub-class nya (jadi isi nya pass)

class Mic_Button(Button):

    def click(self):
        print("Tombol Mic berhasil di click! (Mic Button)") # Tidak boleh di kosongkan / pass

# pencet_1 = Button() >> Akan error, karena class dan method di "Button" hanya berfungsi sebagai blueprint (class abstract)
# pencet_1.click() # Tidak bisa digunakan fungsi nya (sesudah pakai class Abstract)

pencet_2 = Mic_Button()
pencet_2.click()

# Analogi = setiap sub-class button (mic_button / mute_button, dll) harus memiliki fungsi yang sama, yaitu "click",
# sesuai yang ada di super class nya (abstract class nya)