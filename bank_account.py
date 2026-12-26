class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance
        self.history = []

    def deposit(self):
        while True:
            try:
                amount = float(input("Enter how much you want to deposit: "))
            except ValueError:
                print("Enter a number")
                continue
            if amount <= 0:
                print("You must deposit more than 0")
            else:
                self.balance += amount
                print(f"Your deposit is ${amount} and your current balance is ${self.balance}")
                self.history.append(f"Deposit ${amount}")
                break
        
    def withdraw(self):
        if self.balance > 0:
            while True:
                try:
                    amount = float(input("Enter how much you want to withdraw: "))
                except ValueError:
                    print("Enter a number")
                    continue
                if amount <= 0:
                    print("You must withdraw more than 0")
                else:
                    if amount > self.balance:
                        print("You cannot withdraw more than you've got")
                    else:
                        self.balance -= amount
                        print(f"Your withdraw is ${amount} and your current balance is ${self.balance}")
                        self.history.append(f"Withdraw ${amount}")
                        break
        else:
            print("Your balance is 0")
            
    def transfer(self, target):
        if self.balance > 0:
            while True:
                    try:
                        amount = float(input("Enter how much you want to transfer: "))
                    except ValueError:
                        print("Enter a number")
                        continue
                    
                    if amount <= 0:
                        print("You must transfer more than 0")
                    else:
                        if amount > self.balance:
                            print("You cannot transfer more than you've got")
                        else:
                            self.balance -= amount
                            target.balance += amount
                            print(f"Your transfer is ${amount}")
                            self.history.append(f"Transfered ${amount} to {target.name}")
                            target.history.append(f"Received ${amount} from {self.name}")
                            self.display_balance()
                            target.display_balance()
                            break
        else:
            print("Your balance is 0")

    def display_history(self):
        print(f"---{self.name}'s transactions history---")
        for transfer in self.history:
            print(transfer)
        print("-----------------------------------")

    def display_balance(self):
        print("----------------------")
        print(f"Name: {self.name}\n"
              f"Balance: {self.balance}")
        print("----------------------")
