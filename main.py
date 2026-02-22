import products
import store


def start(store_object):
    while True:
        try:
            print("   Store Menu")
            print("   ----------")
            print("1. List all products in store")
            print("2. Show total amount in store")
            print("3. Make an order")
            print("4. Quit")

            user_input = int(input("Please choose a number"))

            if user_input == 1:
                all_products = store_object.get_all_products()
                print("------")
                for i, product in enumerate(all_products, start=1):
                    print(f"{i}. {product.show()}")
                print("------")

            elif user_input == 2:
                print(f"Total of {store_object.get_total_quantity()} in store")

            elif user_input == 3:
                all_products = store_object.get_all_products()
                print("------")
                for i, product in enumerate(all_products, start=1):
                    print(f"{i}. {product.show()}")
                print("------")
                print("When you want to finish order, enter empty text.")
                shopping_list = []
                while True:
                    product_choice_input = input("Which product # do you want?")
                    if product_choice_input == "":
                        break
                    elif 1 <= int(product_choice_input) <= len(all_products):
                        selected_product = all_products[int(product_choice_input) - 1]
                        try:
                            amount_input = int(input("What amount do you want? "))
                            product_amount_tuple = (selected_product, amount_input)
                            shopping_list.append(product_amount_tuple)
                            print("Product added to list!")
                        except ValueError as e:
                            print("Error!", e)

                if len(shopping_list) > 0:
                    try:
                        order_made = store_object.order(shopping_list)
                        print("********")
                        print(f"Order made! Total payment: ${order_made}")
                    except ValueError as e:
                        print("Order cancelled:", e)

            elif user_input == 4:
                break
        except ValueError:
            print("Please enter a valid input")


def main():
    product_list = [products.Product("MacBook Air M2", price=1450, quantity=100),
                    products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
                    products.Product("Google Pixel 7", price=500, quantity=250)
                    ]
    best_buy = store.Store(product_list)
    start(best_buy)


if __name__ == "__main__":
    main()
