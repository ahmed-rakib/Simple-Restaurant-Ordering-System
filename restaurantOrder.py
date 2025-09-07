menu = {
    "1": 60,
    "2": 100,
    "3": 90,
    "4": 50,
    "5": 60,
    "6": 20,
    "7": 50,

}

print("Welcome to the restaurant!\n")
print("Here Is the menu:\n 1.Burger: 60 Tk\n 2.Pizza: 100 Tk\n 3.Pasta: 90 Tk\n 4.Salad: 50 Tk\n 5.Coffee: 60 Tk\n 6.Lemon Tea: 20 Tk\n 7.Ice Cream: 50 Tk")


total_price = 0

item_1 = input("Enter the item number you want to order (1-7): ")

if item_1 in menu:
    total_price += menu[item_1]
    print(f"Item added Successfully! Curent total price is: {total_price}")

else:
    print("Item not available in the menu.")

while True:
    more_order = input("Do you want to order more? (yes/no): ")
    if more_order == "yes":
        item = input("Enter the item number you want to order (1-7): ")

        if item in menu:
            total_price += menu[item]
            print(f"Item added Successfully! Curent total price is: {total_price}")
        
        else:
            print("Item not available in the menu.")

    elif more_order == "no":
        print(f"Thank you for your order.Total Price is {total_price}")
        break

    else:
        print("Invalid input. Please enter 'yes' or 'no'.")
        





