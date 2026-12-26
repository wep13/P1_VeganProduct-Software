#Importing the needed libraries
import csv

def show_help():
    """
    Return the list of the available commands.
    """
    return('The available commands are the following: \n \
    add: adds a product to the inventory \n \
    inventory_list: shows the list of all the products available in the inventory \n \
    sell: records a sale for a product \n \
    profit: shows the total profits \n \
    help: shows all the available commands  \n \
    close: closes the program \n')

def ask_positive_number():
    """
    Ask until the user enters a number >= 0, then return it as a float.
    Both "." and "," are accepted as decimal separator.
    """
    while True:
        try:
            value = float(input().replace(",","."))
            if value>=0:
                return value
            else:
                print('The number must be positive!')
        except ValueError:
            print('Please enter a valid positive number.')

def inventory_list():
    """
    Print all the products in the inventory with their information
    """
    with open("inventory.csv", newline="", encoding="utf-8") as inventory:
        rows = list(csv.reader(inventory))

    if len(rows) <= 1:  # only the header
        print("The inventory is empty.")
        return

    for row in rows:
        print(" | ".join(row))


def add():
    """
    Add a product to the inventory.
    If the product already exists, only its quantity is increased.
    Otherwise, the prices are asked and a new row is added.
    """
    print('What product would you like to add')
    #Keep the name lower case and remove spaces so that "a " is equal to "a"
    name = input().lower().strip()
    print(f'What quantity of {name} would you like to add?')
    quantity = ask_positive_number()

    #Read the CSV file
    with open("inventory.csv", newline="", encoding="utf-8", mode='r') as inventory:
        inventory_dict_r = csv.DictReader(inventory)
        data = []

        #Creating a list of all the row in the inventory
        for row in inventory_dict_r:
            data.append(row)

    #Creating a list of all the item
    item_list = []
    for element in data:
      item_list.append(element['Item'].lower())

    #If the item is already present in the inventory we just need to update his quantity
    if name in item_list:
      index = item_list.index(name)
      data[index]['Quantity'] = float(data[index]['Quantity']) + quantity
      print(f'Item {name} was already present in the inventory. The new quantity has been added.')

    #If the item is not present in the inventory then we need to add a new row
    else:
      print(f'Insert selling price for {name}')
      sell_price = ask_positive_number()
      print(f'Insert buying price for {name}')
      buy_price = ask_positive_number()

      data.append({'Item':name,'Quantity':quantity,'Sell Price':sell_price,'Buy Price':buy_price})
      print(f'ADDED {quantity} X {name}')

    #Now we need to write all the data stored in the list "data" to the file
    with open("inventory.csv", newline="", encoding='utf-8', mode='w') as inventory:
      field_names=['Item','Quantity','Sell Price','Buy Price']
      inventory_dict_w = csv.DictWriter(inventory, fieldnames=field_names)
      inventory_dict_w.writeheader()

      for line in data:
        inventory_dict_w.writerow(line)

def sell():
    """
    Register a sale.
    If the product is not present or the quantity is not enough, an error
    message is shown. The gross and net profit are stored in profits.csv.
    The quantity sold is not subtracted from the inventory.
    """

    #Read the CSV file
    with open('inventory.csv', newline="", encoding="utf-8", mode='r') as inventory:
        inventory_dict_r = csv.DictReader(inventory)
        data = []

        #Creating a list of all the row in the inventory
        for row in inventory_dict_r:
            data.append(row)

    #Creating a list of all the item
    item_list = []
    for element in data:
      item_list.append(element['Item'].lower())

    #Ask the user what product was sold and ensure it is in the inventory
    print('What product was sold?')
    #Keep the name lower case and remove spaces so that "a " is equal to "a"
    name = input().lower().strip()

    if name not in item_list:
        print(f'{name} is not in the inventory')
        return

    #Ask the user which quantity of the product was sold and ensure it is available in the inventory
    print(f'What quantity of {name} was sold?')
    quantity = ask_positive_number()

    index = item_list.index(name)
    inventory_quantity = float(data[index]['Quantity'])

    if quantity >= inventory_quantity:
        print(f'The max quantity of {name} available is {inventory_quantity}')
        return

    #Search for the price of the item in the inventory and print the information
    sell_price = float(data[index]['Sell Price'])
    gross_profit = quantity*sell_price
    buy_price = float(data[index]['Buy Price'])
    net_profit = gross_profit - quantity*buy_price

    print('SALE REGISTERED')
    print(f'{quantity} X {name} : €{sell_price:.2f}')
    print(f'Total: € {gross_profit:.2f}')

    #Update the profit file
    with open('profits.csv', newline="", encoding='utf-8', mode='a') as profit_file:
      field_names = ['Gross Profit', 'Net Profit']
      profit_dict = csv.DictWriter(profit_file, fieldnames=field_names)

      #Check if the file is empty to write the header
      profit_file.seek(0, 2)  #Move to the end of the file
      if profit_file.tell() == 0:  #If file is empty
        profit_dict.writeheader()

      profit_dict.writerow({'Gross Profit':gross_profit, 'Net Profit':net_profit})

def profit():
    """
    Return the total gross and net profit of the sales, in this order.
    """
    #Initialize the list for gross and net profit
    gross_profit = []
    net_profit = []

    with open('profits.csv', newline="", encoding='utf-8', mode='r') as profit_file:
        profit_reader = csv.reader(profit_file)

        #Loop to add element to the lists except the header
        for index,row in enumerate(profit_reader):
            if index >0:
                gross_profit.append(float(row[0]))
                net_profit.append(float(row[1]))

    gross_profit = round(sum(gross_profit),2)
    net_profit = round(sum(net_profit),2)

    return (gross_profit, net_profit)