class User:
    def __init__(self,first_name, last_name, age , born):
        self.first_name = first_name
        self.last_name = last_name
        self.age = age
        self.born =born

    def describe_user(self):
        print(f"Nama depan saya", self.first_name)
        print(f"Nama belakang saya", self.last_name)
        print(f"Umur saya", self.age)
        print(f"Saya lahir di", self.born)
    
    def greet_user(self):
        print("Senang berkenalan dengan mu")

mahasiswac1 = User("Habib","Iskandar Muda", "19", "Kampar")
mahasiswac2 = User("Raihan", "Gunawan", "18", "Pekanbaru")
mahasiswac3 = User("Muhammad", "Irfandi", "19", "Duri")

print(mahasiswac1.first_name)
print(mahasiswac1.last_name)
print(mahasiswac1.age)
print(mahasiswac1.born)
mahasiswac1.describe_user()
mahasiswac1.greet_user()

print()

print(mahasiswac2.first_name)
print(mahasiswac2.last_name)
print(mahasiswac2.age)
print(mahasiswac2.born)
mahasiswac2.describe_user()
mahasiswac2.greet_user()

print()

print(mahasiswac3.first_name)
print(mahasiswac3.last_name)
print(mahasiswac2.age)
print(mahasiswac2.born)
mahasiswac3.describe_user()
mahasiswac3.greet_user()