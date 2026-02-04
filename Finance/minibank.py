import sys
import time


class Account():
    def __init__(self, name: str, budget: int):
        self.name = name
        self.budget = budget
        print(f"New account created: {self.name}")
        print(f"Initial budget: {budget}")

    def deposit(self, ammount: int):
        if ammount < 0:
            print("\nInvalid deposit value!\n")
            return 0
        else:
            self.budget += ammount
            print(f"\nDeposit: {ammount}€ added to your account!\n")

    def balance(self):
        print(f"\nCurrent balance: {self.budget}€\n")

    def withdraw(self, ammount: int):
        if ammount < 0:
            print("\nInvalid withdraw value!\n")
            return 0
        else:
            if self.budget - ammount < 0:
                print("\nThere is not enought balance!")
                return
            self.budget -= ammount
            print(f"\nWithdraw: {ammount}€ less in your account!\n")


def get_account():
    print("=== Welcome to DaniBank ===")
    answer = input("\nDo you want to create a new account? (y/n)")
    while answer != "y" and answer != "n":
        answer = input("Press only 'y' or 'n'")
    if answer == "y":
        name = input("New username: ")
        budget = int(input("Initial deposit(€): "))
        return Account(name, budget)
    elif answer == "n":
        print("\nThank's for contacting DaniBank. We hope to see you soon!\n")
        sys.exit(0)


def navegation(account):
    exit_flag = False
    while not exit_flag:
        account.balance()
        action = int(input("Select one action:\n"
                           "(1)Deposit\n"
                           "(2)withdraw\n"
                           "(3)Exit\n"))
        while action not in range(1, 4):
            action = int(input("Choose a valid option: "))
        if action == 1:
            ammount = int(input("Value to deposit: "))
            account.deposit(ammount)
        elif action == 2:
            ammount = int(input("Value to withdraw: "))
            account.withdraw(ammount)
        elif action == 3:
            print(f"\nGood bye {account.name}!\n")
            exit_flag = True
        if action != 3:
            time.sleep(3)


if __name__ == "__main__":
    account = get_account()
    navegation(account)
