class Product:

    def __init__(self, name, price, quantity):
        if not name:
            raise ValueError("Name cannot be empty.")
        if price < 0:
            raise ValueError("Price cannot be negative.")
        if quantity < 0:
            raise ValueError("Quantity cannot be negative.")
        self.name = name
        self.price = float(price)
        self.quantity = int(quantity)
        self.active = True

    def get_quantity(self):
        return self.quantity


    def set_quantity(self, quantity):
        if quantity <= 0:
            raise ValueError("Quantity cannot be negative or zero.")

        self.quantity = quantity

        if self.quantity == 0:
            self.deactivate()


    def get_price(self):
        return self.price


    def is_active(self):
        return self.active


    def activate(self):
        self.active = True


    def deactivate(self):
        self.active = False


    def show(self):
        print("Name: " + self.name)
        print("Price: " + str(self.price))
        print("Quantity: " + str(self.quantity))

    def buy(self, quantity):
        if not self.active:
            raise Exception("Product is not active.")

        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero.")

        if quantity > self.quantity:
            raise Exception("Not enough items in stock.")

        total_price = self.price * quantity
        self.quantity -= quantity

        if self.quantity == 0:
            self.deactivate()

        return total_price