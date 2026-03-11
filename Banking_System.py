import os

print("--- BANK ---")

class Basics:
    
    def __init__(self, customer_name, acc_no, PIN):
        self.name = customer_name
        self.acc_no = acc_no
        self.__PIN = PIN
        
        # Create a unique file name for each user based on their account number
        self.filename = f"{self.acc_no}_balance.txt"
        # Creating a file that store History.
        self.history_file = f"{self.acc_no}_history.txt"
        
        # Check if the file already exists to load the previous balance
        if os.path.exists(self.filename):
            with open(self.filename, "r") as file:
                self.balance = float(file.read())
        else:
            # If it's a new account, start with 100000.00 and create the file
            self.balance = 100000.00
            self.save_balance()

    def save_history(self, message): 
        with open (self.history_file, "a") as file:
            self.history = file.write(message +"\n")


    def save_balance(self):
        """Saves the current balance to the user's specific text file."""
        with open(self.filename, "w") as file:
            file.write(str(self.balance))

    def money_management(self):
        print("Welcome", self.name)
        self.turn = 0
        self.active = True
        
        while self.turn < 3 and self.active:
            try:
                PIN = int(input("\nEnter your PIN - "))

                if PIN == self.__PIN:

                    while True:
                        print("\nPress the number for;" \
                        "\n\tCheck Balance : 1" \
                        "\n\tDeposit : 2" \
                        "\n\tWithdraw : 3" \
                        "\n\tExit : 4" \
                        "\n\tTo see Transition History : 5" \
                        "")
                        try:
                            want = int(input("What do you want - "))
                        except ValueError:
                            print("Type a number between 1-4.")
                            continue
                        
                        if want == 1:
                            print(f"Your current balance is {self.balance}\n")
                            
                        elif want == 2:
                            try:
                                deposit = float(input("How much money do you want to deposit: "))
                                self.balance += deposit
                                self.save_balance() # Save the new balance to the file!
                                self.save_history(f"Deposited money: {deposit}")
                                print("Your new balance -", self.balance)
                            except ValueError:
                                print("These are not numbers!")
                                
                        elif want == 3:
                            try:
                                withdraw = float(input("How much money do you want to withdraw: "))
                                if withdraw <= self.balance:
                                    self.balance -= withdraw
                                    self.save_balance() # Save the new balance to the file!
                                    self.save_history(f"Withdrawn money: {withdraw}")
                                    print(f"{withdraw} rupees withdrawn from the account.\nYour new balance -", self.balance)
                                else:
                                    print("You don't have that much money.")
                            except ValueError:
                                print("These are not numbers!")
                                
                        elif want == 4:
                            print("Thanks for using this!")
                            print(f"Your Account number is {self.acc_no}.\nYour current balance is {self.balance}")
                            self.active = False
                            break
                            
                        elif want == 5:
                            if os.path.exists(self.history_file):
                                with open (self.history_file, "r") as file:
                                    print(file.read())
                            else:
                                print("No transition history found! Are you a new user")
                        else:
                            print("That's not in our system! Please try again.")
                            
                else:
                    print("Invalid PIN! Access denied!")
                    self.turn += 1

            except ValueError:
                print("These are not numbers. Do you really know the PIN?")


# ----- User Input -----
name = input("Enter your name: ")
while True:
    try:
        Acc_no = input("Enter your account number: ")
        if len(Acc_no) >= 4:
            Acc_no = int(Acc_no)
            break
        else:
            print("Enter at least a 4-digit Account number.")
    except ValueError:
        print("These are not numbers! Please enter your Account number!")

while True:
    try:
        pin = int(input("Enter your PIN: "))
        break
    except ValueError:
        print("These are not numbers! Please enter your PIN!")
    
    
C1 = Basics(name, Acc_no, pin)
C1.money_management()