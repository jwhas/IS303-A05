'''
Jake Haslam
IS 303 - A05

Inventory Tracker
This program models a retail inventory system to manage products, restock items, track health of stock levels, and calculate total asset valuations.

Inputs:
- Product data: name, price, and stock levels (hardcoded in main flow)

Processes:
- Product class: stores details for individual items, calculates total item value,
  and updates stock counts.
- Inventory class: manages a collection of Product objects, adds new items,
  handles restocking search logic, filters low-stock items, and calculates complete inventory value.

Outputs:
- Formatted individual product statuses, low stock alerts, and a full summary report of the entire store inventory.
'''

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def update_stock(self, amount):
        self.quantity += amount

    def calculate_item_value(self):
        return self.price * self.quantity

    def __str__(self):
        return f"{self.name}: ${self.price:.2f} each ({self.quantity} in stock, Total Value: ${self.calculate_item_value():.2f})"


class Inventory:
    def __init__(self, store_name):
        '''Initialize inventory'''
        self.store_name = store_name
        self.products = [] 

    def add_product(self, product):
        '''Add a product'''
        self.products.append(product)

    def restock_product(self, product_name, amount):
        '''Find a product'''
        for product in self.products:
            if product.name.lower() == product_name.lower():
                product.update_stock(amount)
                return True
        return False

    def calculate_total_inventory_value(self):
        """Return valuation of all items."""
        total_value = sum(product.calculate_item_value() for product in self.products)
        return total_value

    def get_low_stock_items(self, threshold=5):
        """Return a list"""
        low_stock = []
        for product in self.products:
            if product.quantity <= threshold:
                low_stock.append(product)
        return low_stock

    def __str__(self):
        """Return a layout of the inventory listing."""
        header = f"--- {self.store_name} Current Inventory ---"
        if not self.products:
            return f"{header}\n  No products currently in stock."
        
        product_list = ""
        for product in self.products:
            product_list += f"\n  - {product}"
        return header + product_list


# --- Main Flow ---
if __name__ == "__main__":
    my_store = Inventory("Sweet Shop")

    prod1 = Product("Premium Single Candies", 5.00, 25)
    prod2 = Product("Elite Specialty Box", 50.00, 3)
    prod3 = Product("Master Sweets  Case", 150.00, 6)
    prod4 = Product("Mystery Box Set", 30.00, 12)

    my_store.add_product(prod1)
    my_store.add_product(prod2)
    my_store.add_product(prod3)
    my_store.add_product(prod4)


    print(my_store)

    print(f"\nInitial Total Inventory Valuation: ${my_store.calculate_total_inventory_value():.2f}")

    print("\n[System Check] Scanning for low stock items...")
    low_items = my_store.get_low_stock_items()
    if low_items:
        for item in low_items:
            print(f" '{item.name}' is running low - only {item.quantity} remaining.")
    else:
        print("  All product item stock levels are normal.")

    target_item = "Elite Specialty Box"
    print(f"\n[Processing Restock Shipment] Adding 10 units to '{target_item}'...")
    restock_success = my_store.restock_product(target_item, 10)
    
    if restock_success:
        print("  Restock applied successfully to database log.")
    else:
        print("  Error: Product not found in store registry.")
        
    print("\n" + "="*50 + "\n")
    print("Updated Store Profile Status:")
    print(my_store)
    print(f"\nNew Total Inventory Valuation: ${my_store.calculate_total_inventory_value():.2f}")