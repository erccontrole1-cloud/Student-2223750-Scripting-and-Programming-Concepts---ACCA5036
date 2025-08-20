#Bakery Stock System Plan

Stock = {}
# User can Add New items For Stock.
def add_New_Item():
    name = input("Enter item name: ").lower()
    quantity = input("Enter item quantity (e.g., 5kg): ")
    Stock[name] = quantity
    print("Item added Sucessfully.")
#This shows the current Stock in the Bakery.
def view_Stock():
    if Stock:
        print("\nCurrent Items in Stock:")
        for item in Stock:
            print(item + ": " + Stock[item])
    else:
        print("The Stock is empty.")
#User can manage and edit items info.
def Edit_items():
    name = input("Enter item name to be update: ").lower()
    if name in Stock:
        quantity = input("Enter a new quantity: ")
        Stock[name] = quantity
        print("Item Edited sucessfully.")
    else:
        print("Item can't be found.")

def Search_items():
    name = input(" item name to be search: ").lower()
    if name in Stock:
        print(name + ": " + Stock[name])
    else:
        print("Item Not found.")
#Control Center Menu User can pick up an option.
def menu():
    while True:
        print("\nStock System Menu")
        print("1. Add New Item")
        print("2. View Stock")
        print("3. Edit a Items")
        print("4. Search for Item")
        print("5. Press to Exit")

        choice = input("Pick up an option now: ")

        if choice == "1":
            add_New_Item()
        elif choice == "2":
            view_Stock()
        elif choice == "3":
            Edit_items()
        elif choice == "4":
            Search_items()
        elif choice == "5":
            print("See You Next Time!")
            break
        else:
            print("Something Wrong!")

menu()

