class Laptop:
    storage_type = "ssd"

    def __init__(self, RAM, storage):
        self.RAM = RAM
        self.storage = storage
    
    #instance methods...

    @classmethod
    def get_storage_type(cls):
        print(f"storage type = {cls.storage_type}")

l1 = Laptop("16gb", "512gb")

# call using class
Laptop.get_storage_type()    # storage type = ssd

# call using object
l1.get_storage_type()        # storage type = ssd