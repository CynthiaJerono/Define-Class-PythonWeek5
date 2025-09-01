# assignment1.py
# 🏗️ Assignment 1 + 🎭 Activity 2

# -----------------------------
# Assignment 1: Design Your Own Class (Smartphone Example)
# -----------------------------

# Base class
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand
        self.model = model
        self.storage = storage

    def info(self):
        return f"{self.brand} {self.model} with {self.storage}GB storage"

    def call(self, number):
        print(f"Calling {number} from {self.model}...")


# Child class with inheritance
class CameraPhone(Smartphone):
    def __init__(self, brand, model, storage, camera_megapixels):
        super().__init__(brand, model, storage)   # inherit attributes
        self.camera_megapixels = camera_megapixels

    def take_photo(self):
        print(f"Taking a photo with {self.camera_megapixels}MP camera on {self.model}")


# -----------------------------
# Activity 2: Polymorphism Challenge
# -----------------------------

# Base class
class Vehicle:
    def move(self):
        pass   # placeholder method


# Child classes with polymorphism
class Car(Vehicle):
    def move(self):
        print("Driving on the road")


class Plane(Vehicle):
    def move(self):
        print("Flying in the sky")


class Boat(Vehicle):
    def move(self):
        print("Sailing on the water")


# -----------------------------
# Testing both activities
# -----------------------------
if __name__ == "__main__":
    # Assignment 1 Tests
    print("=== Assignment 1: Smartphone Classes ===")
    phone1 = Smartphone("Samsung", "Galaxy S25", 512)
    print(phone1.info())
    phone1.call("+254700123456")

    phone2 = CameraPhone("Apple", "iPhone 16 Pro", 256, 48)
    print(phone2.info())
    phone2.take_photo()

    # Activity 2 Tests
    print("\n=== Activity 2: Vehicle Polymorphism ===")
    vehicles = [Car(), Plane(), Boat()]
    for v in vehicles:
        v.move()
