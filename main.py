from bank_account import BankAccount

def main():
    user1 = BankAccount("Andrew", 100)
    user2 = BankAccount("John", 500)

    while True:
        user_choice = input("Enter who will use the banking system (Andrew/John): ").lower()
        if user_choice == "andrew":
            user = user1
            target = user2
            break
        elif user_choice == "john":
            user = user2
            target = user1
            break
        else:
            print("Incorrect choice")

    while True:
        print("--- Banking System ---")
        menu_choice = input("1. Deposit\n"
                            "2. Withdraw\n"
                            "3. Transfer\n"
                            "4. Transaction history\n"
                            "5. Display balance\n"
                            "6. Change the user\n"
                            "7. Exit\n")
        if menu_choice == "1":
            user.deposit()
        elif menu_choice == "2":
            user.withdraw()
        elif menu_choice == "3":
            user.transfer(target)
        elif menu_choice == "4":
            user.display_history()
        elif menu_choice == "5":
            user.display_balance()
        elif menu_choice == "6":
            while True:
                user_choice = input("Enter who will use the banking system (Andrew/John): ").lower()
                if user_choice == "andrew":
                    user = user1
                    target = user2
                    break
                elif user_choice == "john":
                    user = user2
                    target = user1
                    break
                else:
                    print("Incorrect choice")
        elif menu_choice == "7":
            print("Exiting the program. Have a nice day")
            break
        else:
            print("Incorrect choice. Please try again")

main()
