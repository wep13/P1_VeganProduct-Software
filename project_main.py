import os

from project_functions import(
    show_help,
    inventory_list,
    add,
    sell,
    profit
)

print('Welcome to the software of BioMarket s.a.s')
print('Type a command to execute an action. To see all the possible commands try with "help" \n')

#Verify if the inventory file is present in the directory, if not create it
if os.path.isfile("inventory.csv"):
    pass

else:
    with open("inventory.csv", mode='w', newline='', encoding='utf-8') as inventory:
        inventory.write("Item,Quantity,Sell Price,Buy Price\n")

#Verify if the profit file is present in the directory, if not create it
if os.path.isfile("profits.csv"):
    pass

else:
    with open("profits.csv", mode='w', newline='', encoding='utf-8') as profit_file:
        profit_file.write("Gross Profit,Net Profit\n")

commands_list = ['add','inventory_list','sell','profit','help','close']

while True:
    command = input('Insert a command: ')
    command = command.strip().lower()

    assert command in commands_list, ('Invalid command. \n'+show_help())

    if command == 'help':
        print(show_help())

    elif command =='inventory_list':
        inventory_list()

    elif command =='add':
        add()

    elif command =='sell':
        sell()

    elif command =='profit':
        gross_profit, net_profit = profit()
        print('Gross Profit:', gross_profit)
        print('Net Profit:', net_profit)

    elif command =='close':
        print('Closing the program')
        break

    else:
        print('Invalid command')
        print(show_help())
