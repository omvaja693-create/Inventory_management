inventory = []

print('Welcome to inventory management system!!!')

while True:
    
    print('press 1 to add new item')
    print('press 2 to restock item')
    print('press 3 to sell a item')
    print('press 4 to view low stock')
    print('press 5 to generate total inventory value')
    print('press 6 to see inventory')
    print('press 0 to exit')


    choise = int(input('Enter the choise:'))

    match choise:
        case 1:

            item = input('Enter the item:')
            ID = int(input('Enter the ID:'))
            price = int(input('Enter the price:'))
            quantity = int(input('Enter the quantity:'))

            new_inventory = {'item':item,'ID':ID,'price':price,'quantity':quantity}
            inventory.append(new_inventory)
            print('your new inventory added sucessfully!!!')

        case 2:

            ID = int(input('Enter the ID:'))
            new_stock = int(input('Enter new stock'))

            for inv in inventory:
                if inv == ID:
                    inv['quantity'] = new_stock
            print('restock in inventory id',ID,'Compleated Sucessfully!!!' )

        case 3:

            ID = int(input('Enter the ID:'))
            qyt = int(input('Enter quantity to sell:'))

            for inv in inventory:
                if inv['ID'] == ID:
                    inv['quantity'] -= qyt
                    print('sold sucessfully...')
                    if inv ['quantity'] <  10:
                        print(f'quantity for{inv['item']} must be restock urgently')
                
        case 4:
            print('====low_Stock====')
            found_low_stock = False

            for inv in inventory:
                if inv['quantity'] > 10:
                    print(f'Name:{inv['item']},ID:{inv['ID']},Quantity:{inv['quantity']}')
                    found_low_stock = True

            if not found_low_stock:
                print('All items are well-stocked...')


        case 5:
            total_value = 0
            item_total = print(inventory['quantity']*['price'] )
            total_value += item_total
            print(f'total of your inventory is{total_value}')
        case 6:
            for inv in inventory:
                print(f'Item:{inv['item']},ID:{inv['ID']},Price:{inv['price']},Quantity:{inv['quantity']}')

            

          
                    
            


            
                    

            
