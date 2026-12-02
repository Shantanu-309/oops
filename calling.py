class Smartphone():
    def __init__(self,brand,model,storage_capacity,display_specs):
        self.brand = brand
        self.model = model
        self.storage_capacity = storage_capacity
        self.display_specs = display_specs




phone1 = Smartphone("apple","IPhone_15","256gb","This is a 256GB Apple iPhone 15.")
phone2 = Smartphone("samsung","s24","512gb","samsung s24 yo ")

print(phone2.model)
