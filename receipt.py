import datetime
import random
import textwrap

class FancyReceipt:
    def __init__(self, store_name="Awesome Store", store_address="123 Main St, Cityville"):
        self.store_name = store_name
        self.store_address = store_address
        self.items = []
        self.receipt_id = f"R{random.randint(10000, 99999)}"
        self.transaction_date = datetime.datetime.now()
        
    def add_item(self, name, price, quantity=1):
        """Add an item to the receipt"""
        self.items.append({
            'name': name,
            'price': price,
            'quantity': quantity
        })
    
    def calculate_subtotal(self):
        """Calculate the subtotal"""
        return sum(item['price'] * item['quantity'] for item in self.items)
    
    def calculate_tax(self, tax_rate=0.08):
        """Calculate tax amount"""
        return self.calculate_subtotal() * tax_rate
    
    def calculate_total(self, tax_rate=0.08):
        """Calculate total amount"""
        subtotal = self.calculate_subtotal()
        tax = self.calculate_tax(tax_rate)
        return subtotal + tax
    
    def print_receipt(self, tax_rate=0.08, width=40):
        """Generate and print the fancy receipt"""
        
        # Header
        print("=" * width)
        print(self.store_name.center(width))
        print(self.store_address.center(width))
        print("=" * width)
        
        # Transaction info
        print(f"Receipt ID: {self.receipt_id}")
        print(f"Date: {self.transaction_date.strftime('%Y-%m-%d %H:%M:%S')}")
        print("-" * width)
        
        # Items
        print(f"{'ITEM':<20} {'QTY':>5} {'PRICE':>10} {'TOTAL':>10}")
        print("-" * width)
        
        for item in self.items:
            item_total = item['price'] * item['quantity']
            # Wrap long item names
            name_lines = textwrap.wrap(item['name'], width=18)
            for i, line in enumerate(name_lines):
                if i == 0:
                    print(f"{line:<20} {item['quantity']:>5} ${item['price']:>9.2f} ${item_total:>9.2f}")
                else:
                    print(f"{line:<20}")
        
        print("-" * width)
        
        # Totals
        subtotal = self.calculate_subtotal()
        tax = self.calculate_tax(tax_rate)
        total = self.calculate_total(tax_rate)
        
        print(f"{'Subtotal:':<30} ${subtotal:>8.2f}")
        print(f"{'Tax (' + str(tax_rate*100) + '%):':<30} ${tax:>8.2f}")
        print(f"{'Total:':<30} ${total:>8.2f}")
        
        print("=" * width)
        
        # Footer
        print("THANK YOU FOR YOUR BUSINESS!".center(width))
        print("Please come again!".center(width))
        print("=" * width)
        
        # Return receipt data
        return {
            'receipt_id': self.receipt_id,
            'subtotal': subtotal,
            'tax': tax,
            'total': total,
            'item_count': len(self.items)
        }

def main():
    # Create a receipt instance
    receipt = FancyReceipt(
        store_name="Fancy Boutique",
        store_address="456 Fashion Ave, Style City"
    )
    
    # Add some sample items
    receipt.add_item("Designer T-Shirt", 29.99, 2)
    receipt.add_item("Premium Jeans", 89.50, 1)
    receipt.add_item("Leather Wallet", 45.00, 1)
    receipt.add_item("Gift Card", 25.00, 1)
    receipt.add_item("Summer Sunglasses (Limited Edition)", 75.00, 1)
    
    # Print the receipt
    print("\n" + "✨ FANCY RECEIPT GENERATOR ✨".center(50))
    print()
    
    receipt_data = receipt.print_receipt(tax_rate=0.085)  # 8.5% tax
    
    print(f"\nTransaction Summary:")
    print(f"Items purchased: {receipt_data['item_count']}")
    print(f"Receipt ID: {receipt_data['receipt_id']}")

if __name__ == "__main__":
    main()