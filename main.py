import json

class OperationalSystemStore:
    def __init__(self):
        self.customers = []
        self.sales_records = []

    def add_customer(self):
        name = input("Enter customer name: ")
        email = input("Enter customer email: ")
        self.customers.append({'name': name, 'email': email})
        print(f'Customer {name} added successfully!')

    def record_sale(self):
        customer_name = input("Enter the name of the customer: ")
        item = input("Enter the item sold: ")
        amount = float(input("Enter the amount: "))
        self.sales_records.append({'customer_name': customer_name, 'item': item, 'amount': amount})
        print(f'Sale recorded: {item} sold to {customer_name} for ${amount:.2f}.')

    def export_reports(self):
        with open('sales_report.json', 'w') as f:
            json.dump(self.sales_records, f, indent=4)
        print('Sales report exported successfully!')

    def menu(self):
        while True:
            print('\n--- Operational System Store Menu ---')
            print('1. Add Customer')
            print('2. Record Sale')
            print('3. Export Reports')
            print('4. Exit')
            choice = input('Enter your choice: ')

            if choice == '1':
                self.add_customer()
            elif choice == '2':
                self.record_sale()
            elif choice == '3':
                self.export_reports()
            elif choice == '4':
                print('Exiting the system. Goodbye!')
                break
            else:
                print('Invalid choice. Please enter a number between 1 and 4.')

# Run the store system
if __name__ == '__main__':
    store = OperationalSystemStore()
    store.menu()