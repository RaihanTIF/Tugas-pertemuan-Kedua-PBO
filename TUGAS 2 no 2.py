class Restaurant :
    "class ini adalah blueprint dari objek yang ingin kita buat"
    def __init__(self, restauran_name, cuisine_tpye):
        self.restaurant_name = restauran_name
        self.cuisine_type = cuisine_tpye

    def describe_restaurant(self):
        print(f"Nama Restaurant ", self.restaurant_name)
        print(f"Jenis Makanan", self.cuisine_type)

    def open_restaurant(self):
        print(f"Restaurant Sekarang Buka")

restaurant1 = Restaurant( "Ampera", "Masakan serba 10k")
restaurant2 = Restaurant( "Pizza House", "Makanan Italia")
restaurant3 = Restaurant( "Ramen Ichiraku", "Makanan Jepang ")

print(restaurant1.restaurant_name)
print(restaurant1.cuisine_type)
restaurant1.describe_restaurant()
restaurant1.open_restaurant()

print()

print(restaurant2.restaurant_name)
print(restaurant2.cuisine_type)
restaurant2.describe_restaurant()
restaurant2.open_restaurant()

print()

print(restaurant2.restaurant_name)
print(restaurant2.cuisine_type)

restaurant3.describe_restaurant()
restaurant3.open_restaurant()