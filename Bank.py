import json
class Bank:
    def __init__(self, filename="bank.json"):
        self.filename = filename 
        try:
            with open(self.filename, "r") as f:
                self.accounts = json.load(f)
        except FileNotFoundError:
            self.accounts = {}
    def save(self):
        with open(self.filename, "w") as f:
            json.dump(self.accounts, f)
    def create_account(self):
        name = input("Please enter your name to create an account: ").strip().lower()
        if name in self.accounts:
            print("This name already exists. please pick a name name.")
        else:
            self.accounts[name] = 0
            print(f"Welcome {name}, your account has been created successfully")
            self.save()
    def balance(self):
        name = input("Enter your name to check your balance: ").strip().lower()
        if name in self.accounts:    
            print(f"your balance is: {self.accounts[name]} dollars\n")
        else:
            print("This account does not exist.")
    def deposit(self):
        sender = input("Enter the name of your account: ").strip().lower()
        reciever = input("Enter the name of the account you would like to deposit to: ").strip()
        amount = input("Enter the amount of money you would like to deposit: ")
        if not amount.isdigit() or int(amount) <= 0:
            print("Invalid amount.")
            return
        amount = int(amount)
        if sender in self.accounts and reciever in self.accounts:
            if self.accounts[sender] >= amount:
                self.accounts[sender] -= amount
                self.accounts[reciever] += amount
                print(f"You have successfully deposited {amount} dollars to {reciever}\n" 
                      f"your current balance is: {self.accounts[sender]}\n")
                self.save()
            else:
                print("insufficient funds")
        else:
            print("The account you have entered does not exist")
            
    def withdraw(self):
        name = input("Enter the name of your account: ").strip().lower()
        amount = input("Enter the amount you would like to withdraw: ")
        if not amount.isdigit() or int(amount) <= 0:
            print("Invalid amount.")
            return
        amount = int(amount)
        if name in self.accounts:
            if self.accounts[name] >= amount:
                self.accounts[name] -= amount
                self.save()
                print(f"{amount} dollars has been withdrawn from your account.\n" 
                      f"current balance: {self.accounts[name]}\n")
            else:
                print("insufficient funds.")
        else:
            print("This account does not exist.")
def main():
    app = Bank()
    if "main" not in app.accounts:
        app.accounts["main"] = 10000000
        app.save()
    while True:   
        print("------Bank------ -\n"
            "1. Create Account\n"
            "2. Check Balance\n"
            "3. Deposit\n"
            "4. Withdraw\n"
            "5. Exit\n")
        choice = input("Choose an option (1-5): ")
        if choice == "1":
            app.create_account()
        elif choice == "2":
            app.balance()
        elif choice == "3":
            app.deposit()
        elif choice == "4":
            app.withdraw()
        elif choice == "5":
            print("Goodbye!")
            break
main()
        