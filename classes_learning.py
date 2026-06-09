# 1. We design the Blueprint (The Class)
class Car:
    # The Setup Constructor: This defines the traits (Attributes) every car must have
    def __init__(self, color, max_speed):
        self.color = color          # Attribute 1
        self.max_speed = max_speed  # Attribute 2
        self.fuel = 100             # Attribute 3 (Starts full for every car)

    # An Action (Method) the car can perform
    def drive(self):
        self.fuel -= 10
        print(f"The {self.color} car drives! Fuel is now {self.fuel}%.")

# 2. We use the blueprint to build two totally separate cars (Objects)
player_one_car = Car("Red", 250)
player_two_car = Car("Blue", 180)

# 3. We make the objects do actions!
player_one_car.drive()
player_two_car.drive()

# Check their specific data
print(f"Player One's car color is: {player_one_car.color}")
print(f"Player Two's car max speed is: {player_two_car.max_speed}")