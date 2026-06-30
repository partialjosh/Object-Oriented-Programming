class Button:

    def click(self):
        print("Tombol berhasil di click! (Class Button)")

class Mic_Button(Button):

    def click(self):
        print("Tombol Mic berhasil di click! (Mic Button)")

pencet_1 = Button()
pencet_2 = Button()


pencet_1.click() # Masih bisa digunakan fungsi nya (sebelum pakai class Abstract)
pencet_2.click()
