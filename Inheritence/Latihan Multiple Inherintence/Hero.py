class Hero:

	def __init__(self,name):
		# Blueprint: induk mendefinisikan atribut dasar yang wajib dimiliki semua hero.
		self.health_pool = [0,100,200,300,400,500]
		self.attPower_pool = [0,10,20,30,40,50]
		self.armor_pool = [0,1,2,3,4,5]
		self.__name = name
		self.__exp = 0
		self.__level = 0
		
        

	def show_info(self):
		print(f"\n\tlevel: {self.__name}\n\thealth: {self.__health} \n\tattPower: {self.__attPower} \n\tarmor: {self.__armor}")

	@property
	def health_pool(self):
		pass

	@property
	def attPower_pool(self):
		pass

	@property
	def armor_pool(self):
		pass

	@property
	def levelUp(self):
		pass

	@property
	def gainExp(self):
		pass

	@health_pool.setter
	def health_pool(self,input):
		self.__health_pool = input

	@attPower_pool.setter
	def attPower_pool(self,input):
		self.__attPower_pool = input

	@armor_pool.setter
	def armor_pool(self,input):
		self.__armor_pool = input

	@gainExp.setter
	def gainExp(self,input):
		self.__exp += input
		if(self.__exp >= 100):
			self.levelUp = self.__exp//100
			self.__exp %= 100

	@levelUp.setter # Menggunakan property (@) dan juga setter agar dapat menerima input default / manual dari self.levelUp
	def levelUp(self,input):
		self.__level += input
		self.__health = self.__health_pool[self.__level]
		self.__attPower = self.__attPower_pool[self.__level]
		self.__armor = self.__armor_pool[self.__level]


class HeroIntelligent(Hero):

	def __init__(self,name):
		super().__init__(name)
		self.health_pool = [0,50,100,150,200,250]
		self.attPower_pool = [0,20,40,60,80,100]
		self.armor_pool = [0,0.5,1,1.5,2,2.5]
		self.levelUp = 1 
		# Ketika HeroIntelligent diinisialisasi, maka ia akan langsung mendapatkan "level 1" dan juga level 1 ini akan
		# mempengaruhi health,att power, dan armor pool yang ada dan diinisialisasi melalui setter level.up


class HeroStrength(Hero):

	def __init__(self,name):
		super().__init__(name)
		self.health_pool = [0,200,300,400,500,600]
		self.attPower_pool = [0,20,40,60,80,100]
		self.armor_pool = [0,2,4,6,8,10]
		self.levelUp = 1
		
h1 = HeroIntelligent("Josh")
print(h1.__dict__)
h1.show_info()

h2 = HeroIntelligent("pelo")

h2.gainExp = 200 # Karena gainExp adalah property dengan setter, "="" dipakai untuk property setter, sedangkan () dipakai untuk method/fungsi.
h2.show_info()