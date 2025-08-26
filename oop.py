
# Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def power_on(self):
        return f"{self.brand} {self.model} is now ON."
    
    def power_off(self):
        return f"{self.brand} {self.model} is now OFF."

# Inherited class
class Smartphone(Device):
    def __init__(self, brand, model, storage, camera):
        super().__init__(brand, model)   # call parent constructor
        self.storage = storage
        self.camera = camera
    
    def take_photo(self):
        return f"{self.brand} {self.model} takes a {self.camera}MP photo."
    
    def install_app(self, app_name):
        return f"Installing {app_name} on {self.brand} {self.model}"

# Objects
phone1 = Smartphone("Apple", "iPhone 14", "128GB", 12)
phone2 = Smartphone("Samsung", "Galaxy S23", "256GB", 50)

# Test
print(phone1.power_on())
print(phone1.take_photo())
print(phone2.install_app("WhatsApp"))
print(phone2.power_off())


