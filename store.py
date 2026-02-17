from products import Product

class Store:

    def __init__(self, list_of_products = None):
        if list_of_products is None:
            self.list_of_products = []
        else:
            self.list_of_products = list_of_products

    def add_product(self, product):
        self.list_of_products.append(product)

    def remove_product(self, product):
        self.list_of_products.remove(product)

    def get_total_quantity(self) -> int:
        total_quantity = 0
        for product in self.list_of_products:
            total_quantity += Product.get_quantity(product)
        return total_quantity

    def get_all_products(self) -> list[Product]:
        active_product = []
        for product in self.list_of_products:
            if product.is_active():
                active_product.append(product)
        return active_product

    def order(self, shopping_list) -> float:
        total_price = 0
        for [product, quantity] in shopping_list:
            total_price += product.get_price() * quantity
        return total_price