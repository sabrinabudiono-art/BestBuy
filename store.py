from products import Product


class Store:
    """
    Represents a store that manages multiple products.
    """

    def __init__(self, list_of_products=None):
        """
        Initialize a Store instance.
        """
        if list_of_products is None:
            self.list_of_products = []
        else:
            self.list_of_products = list_of_products

    def add_product(self, product):
        """
        Add a product to the store.
        """
        self.list_of_products.append(product)

    def remove_product(self, product):
        """
        Remove a product to the store.
        """
        self.list_of_products.remove(product)

    def get_total_quantity(self) -> int:
        """
        Calculate the total quantity of all products in the store.
        """
        return sum(product.get_quantity() for product in self.list_of_products)

    def get_all_products(self) -> list[Product]:
        """
        Retrieve all active products in the store.
        """
        return [p for p in self.list_of_products if p.is_active()]

    def order(self, shopping_list) -> float:
        """
        Process a customer order and returns its total price.
        """
        total_price = 0
        product_totals = {}

        for product, quantity in shopping_list:
            if quantity <= 0:
                raise ValueError("Quantity must be greater than 0.")
            if product not in product_totals:
                product_totals[product] = 0
            product_totals[product] += quantity

        for product, total_quantity in product_totals.items():
            if total_quantity > product.get_quantity():
                raise ValueError ("Error while making order! Quantity larger than what exists")

        for [product, quantity] in shopping_list:
            total_price += product.buy(quantity)
        return total_price
