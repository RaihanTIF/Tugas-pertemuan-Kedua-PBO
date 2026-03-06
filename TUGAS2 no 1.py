class Restaurant :
    def __init__(self, restauran_name, cuisine_tpye):
        self.restaurant_name = restauran_name
        self.cuisine_type = cuisine_tpye

    def describe_restaurant(self):
        print(f"Nama Restaurant ", self.restaurant_name)
        print(f"Jenis Makanan", self.cuisine_type)

    def open_restaurant(self):
        print(f"Restaurant Sekarang Buka")

restaurant1 = Restaurant( "Ampera", "Masakan serba 10k")

print(restaurant1.restaurant_name)
print(restaurant1.cuisine_type)

restaurant1.describe_restaurant()
restaurant1.open_restaurant()
    