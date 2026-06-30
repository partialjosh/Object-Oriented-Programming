from abc import ABC,abstractmethod

class Button(ABC):

    def __init__(self,link):
        self.link = link
        
    @abstractmethod # Harus ada > untuk memaksa sub_class nya harus memiliki method yang sama
    def click(self):
        pass # Hanya blueprint method yang diperlukan untuk sub-class nya (jadi isi nya pass)

    @property
    @abstractmethod
    def set_link(self,link):
        pass

class Mic_Button(Button):

    @Button.set_link.setter
    def set_link(self,input):
        self.link = input

    @set_link.getter
    def set_link(self):
        return self.link
    
    def click(self):
        print(f"Tombol Mic berhasil di click! (Mic Button) > Diarahkan {self.link}")


pencet_1 = Mic_Button("www.google.com")
pencet_1.click()