class Restaurant:
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f'Название ресторана: {self.restaurant_name}')
        print(f'Тип кухни: {self.cuisine_type}')

    def open_restaurant(self):
        print(f'{self.restaurant_name} открыт!')

newRestaurant = Restaurant("Германия", "Вкусная")
newRestaurant.describe_restaurant()

newRestaurant2 = Restaurant("Китай", "Китайская")
newRestaurant2.describe_restaurant()

newRestaurant3 = Restaurant("Япония", "Японская")
newRestaurant3.describe_restaurant()