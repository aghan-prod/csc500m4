class ItemToPurchase:
    item_name = ""
    item_price = 0.0
    item_quantity = 0

    def __init__(self):
        self.item_name = "none"
        self.item_price = 0.0
        self.item_quantity = 0

    def print_item_cost(self):
        print("{} {} @ ${:.2f} = ${:.2f}".format(self.item_name, self.item_quantity, self.item_price, self.item_quantity * self.item_price))


def create_item():
    item = ItemToPurchase()

    item.item_name = input("Enter the item name: ")
    while True:
        try:
            item.item_price = float(input("Enter the item price: "))
            if item.item_price < 0:
                print("Price cannot be negative")
                continue
            break
        except ValueError:
            print("Invalid price")

    while True:
        try:
            item.item_quantity = int(input("Enter the item quantity: "))
            if item.item_quantity < 0:
                print("Quantity cannot be negative")
                continue
            break
        except ValueError:
            print("Invalid quantity")

    return item

print("Item 1")
item1 = create_item()
print("Item 2")
item2 = create_item()

print("TOTAL COST")

item1.print_item_cost()
item2.print_item_cost()

print("Total: ${:.2f}".format(item1.item_price * item1.item_quantity + item2.item_price * item2.item_quantity))
