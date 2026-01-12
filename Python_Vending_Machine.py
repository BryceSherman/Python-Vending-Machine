
from inventory import Inventory
from transactionitem import TransactionItem


def process_inventory():
    inventory_list = []
    with open("VMInventory.txt", "r") as file:
        while True:

            item_id = file.readline().strip()
            if item_id == '':
                break

            name = file.readline().strip()
            stock = file.readline().strip()
            price = file.readline().strip()

            stock = int(stock)
            price = float(price)

            inventory_item = Inventory(item_id, name, stock, price)
            inventory_list.append(inventory_item)

    return inventory_list


def print_inventory(inventory_list):
    # Retro vending machine header
    print("\n╔══════════════════════════════╗")
    print("║    PYTHON VENDING MACHINE    ║")
    print("╚══════════════════════════════╝")

    print("\nCode  Item                 Price   Stock")
    print("----- -------------------- ------- -----")

    for item in inventory_list:
        # Treat the existing numeric ID as the vending “code”
        print(f"{str(item.get_id()):<5} {item.get_name():<20} ${item.get_price():.2f}  {item.get_stock()}")

    print('\nEnter "0" to finish and print your receipt.')


def get_item_id(inventory_list):
    while True:
        input_id = input('\nEnter item code (or "0" to finish): ').strip().upper()

        if input_id == '0':
            return '0'

        for item in inventory_list:
            if str(item.get_id()).strip().upper() == input_id:
                return item.get_id()

        print('Input was invalid.')


def write_updated_inventory(inventory_list):
    with open("UpdatedInventory.txt", "w") as file:
        for item in inventory_list:
            file.write(str(item.get_id()) + "\n")
            file.write(item.get_name() + "\n")
            file.write(str(item.get_stock()) + "\n")
            file.write(str(item.get_price()) + "\n")


def print_invoice(transaction_list):
    print('\nINVOICE')
    print('ID\tItem\t\t\tQuantity\tPrice\tTotal')

    subtotal = 0

    for item in transaction_list:
        line_total = item.calc_cost()
        subtotal += line_total

        print(f'{item.get_id()}\t{item.get_name():<20}\t{item.get_quantity()}\t\t${item.get_price():.2f}\t${line_total:.2f}')

    tax = subtotal * 0.085
    total = subtotal + tax

    print(f'\nSubtotal:\t${subtotal:.2f}')
    print(f'Tax (8.5%):\t${tax:.2f}')
    print(f'Total:\t\t${total:.2f}\n')




def main():
    inventory_list = process_inventory()
    transaction_list = []

    print('\nWelcome to the inventory system!')

    while True:
        print_inventory(inventory_list)

        item_id = get_item_id(inventory_list)
        if item_id == '0':
            break

        selected_item = None
        for item in inventory_list:
            if item.get_id() == item_id:
                selected_item = item
                break

        if selected_item is None:
            print('Item not found.')
            continue

        while True:
            try:
                quantity = int(input('Please enter the desired quantity (negative quantity for return): '))
            except ValueError:
                print('Input was invalid.')
                continue

            if quantity == 0:
                print('Input was invalid.')
                continue

            if quantity > 0:
                if selected_item.purchase(quantity):
                    t_item = TransactionItem()
                    t_item.set_id(selected_item.get_id())
                    t_item.set_name(selected_item.get_name())
                    t_item.set_quantity(quantity)
                    t_item.set_price(selected_item.get_price())
                    transaction_list.append(t_item)
                else:
                    print('Sorry, we do not have enough stock.')
                break
            else:
                selected_item.restock(-quantity)
                t_item = TransactionItem()
                t_item.set_id(selected_item.get_id())
                t_item.set_name(selected_item.get_name())
                t_item.set_quantity(quantity)
                t_item.set_price(selected_item.get_price())
                transaction_list.append(t_item)
                break

    if not transaction_list:
        print('\nThank you for visiting!')
    else:
        print_invoice(transaction_list)

    write_updated_inventory(inventory_list)


if __name__ == '__main__':
    main()
