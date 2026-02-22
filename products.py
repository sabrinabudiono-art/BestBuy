class Product:
    """
    Represents a specific product available in the store.
    It contains name, price and quantity.
    """

    def __init__(self, name, price, quantity):
        """
        Initialize a Product instance.
        """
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

    def get_quantity(self) -> int:
        """
        Get the current available quantity of the product.
        """
        return self.quantity

    def set_quantity(self, quantity):
        """
        Set a new quantity of the product.
        """
        if quantity < 0:
            raise ValueError("Quantity cannot be negative")

        self.quantity = quantity

        if self.quantity == 0:
            self.deactivate()

    def is_active(self) -> bool:
        """
        Check whether the product is active.
        """
        return self.active

    def activate(self):
        """
        Activate the product.
        """
        self.active = True

    def deactivate(self):
        """
        Activate the product.
        """
        self.active = False

    def show(self):
        """
        Return a string representation of the product.
        """
        return f"{self.name}, Price: ${self.price}, Quantity: {self.quantity}"

    def buy(self, quantity):
        """
        Purchase a specified quantity of the product.
        Reduces the available stock and returns the total price.
        If stock reaches zero, the product is automatically deactivated.
        """
        if not self.active:
            raise Exception ("Product is not active.")

        if quantity <= 0:
            raise ValueError ("Quantity must be greater than zero.")

        if quantity > self.quantity:
            raise ValueError ("Not enough items in stock.")

        total_price = self.price * quantity
        self.quantity -= quantity

        if self.quantity == 0:
            self.deactivate()

        return total_price
