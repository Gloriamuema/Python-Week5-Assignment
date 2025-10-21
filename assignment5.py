# Base class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"


# Derived class (inheritance)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        # Call parent class constructor
        super().__init__(brand, model)
        self.storage = storage
        self.battery = battery

    def call(self, contact):
        print(f"📞 Calling {contact} using {self.brand} {self.model}...")

    def charge(self):
        print(f"⚡ {self.brand} {self.model} is charging... Battery at {self.battery}%")

    def phone_info(self):
        return f"{self.device_info()} | Storage: {self.storage}GB | Battery: {self.battery}%"


# Create objects of Smartphone
phone1 = Smartphone("Apple", "iPhone 14", 128, 80)
phone2 = Smartphone("Samsung", "Galaxy S23", 256, 65)

# Test methods
print(phone1.phone_info())
phone1.call("Gloria")
phone1.charge()

print("\n" + phone2.phone_info())
phone2.call("John")
