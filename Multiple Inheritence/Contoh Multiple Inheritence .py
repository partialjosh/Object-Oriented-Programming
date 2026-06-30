class Team:
    
    def SetTeam(self,team):
        self.team = team
        print(f"Team hero anda adalah team {team}")
    
    @property
    def pilih_tim(self): # Tidak boleh ada parameter selain self di def @property
        return self.team

    @pilih_tim.setter
    def pilih_tim(self,team):
        self.team = team

class Tipe:

    def SetTipe(self,tipe):
        self.tipe = tipe
        print(f"Tipe role hero anda adalah = {tipe}")

class Hero(Team,Tipe):
    def __init__(self,nama,darah):
        self.nama = nama
        self.darah = darah


h1 = Hero("JoshKurniawawan", 100) # Objek berlaku di class Hero
h1.SetTeam("Merah")               # Di fungsi "SetTeam" berlaku sebagai class Team
h1.SetTipe("Assasin")             # Di fungsi "SetTipe" berlaku sebagai class Tipe
print(h1.__dict__)

# Pilih tim menggunkan property setter
h1.pilih_tim = "Putih"
print(h1.pilih_tim)