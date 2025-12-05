class Laptop:
    storage_type = "ssd"

    def __init__(self, RAM, storage):
        self.RAM = RAM
        self.storage = storage

    #instance methods...


    #class methods...
    
    @staticmethod
    def calc_discount(price, discount):
        final_price = price - (discount * price / 100)
        print(f"discounted price = {final_price}")
    

l1 = Laptop("16gb", "512gb")

l1.calc_discount(40_000, 10)  # 40_000 = 40000
