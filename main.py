def display_menu():
    print("Personal Expense Tracker")
    print("Enter your choice:")
    print("Type '1' to add an expense")
    print("Type '2' to view expenses")
    print("Type '3' to search expenses by date")
    print("Type '4' to delete an expense")
    print("Type '5' to show total expenses")
    print("Type '6' to view expenses by category")
    print("Type '7' to exit the program")

def main():
    while True:
        display_menu()
        option = input()
        if option == '1':
            add_expense()
        elif option == '2':
            view_expense()
        elif option == '3':
            search_expense()
        elif option == '4':
            del_expense()
        elif option == '5':
            total_expense()
        elif option == '6':
            category_expense()
        elif option == '7':
            print("Thankyou for visiting")
            break
        else:
            print("Invalid option")

def add_expense():
    print("not implemented yet")

def view_expense():
    print("not implemented yet")

def search_expense():
    print("not implemented yet")

def del_expense():
    print("not implemented yet")

def total_expense():
    print("not implemented yet")

def category_expense():
    print("not implemented yet")

if __name__ == "__main__":
    main()