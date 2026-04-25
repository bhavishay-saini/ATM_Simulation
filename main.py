from show_balance import show
from deposit import deposit
from withdraw import withdraw
from statement import show_statement

def atm():
    while True: # Infinite loop as required
        print("\n--- ATM MENU ---")
        print("1. Check Balance")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Statement")
        print("5. Exit")
        
        try:
            choice = int(input("Enter choice: "))
            
            if choice == 1: show()
            elif choice == 2: deposit()
            elif choice == 3: withdraw()
            elif choice == 4: show_statement()
            elif choice == 5:
                print("Thank you")
                break
            else:
                print("Invalid choice")
        except ValueError:
            print("Please enter a valid number")

atm()