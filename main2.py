import datetime
import random
import asyncio
import time
import threading
class Bank:
    def __init__(self):
        self.accounts=[]
    def add_account(self,ACC):
        self.accounts.append(ACC)
    def display_account(self):
        for account in self.accounts:
            account.display()
class Account:

    bank_name= "SBI"
    def __init__(self, name , __balance):
        self.name = name
        # self.account_no = account_no
        self.__balance = __balance
        
        self.account_no = random.randint(900,999)
        







    def display(self):
        print("Name:", self.name)
        print("Account No:", self.account_no)
        print("Balance:", self.__balance)

    def set_balance(self , amount):
        self.__balance = amount

    def get_balance(self):
        return self.__balance
    
    def deposit(self , add_amount):
        self.__balance = self.__balance + add_amount 

    def withdraw(self ,Withdraw_ammount):
        if Withdraw_ammount > self.__balance:
            raise ValueError("Insufficient balance for withdrawal.")
        else:
            self.__balance = self.__balance - Withdraw_ammount
            print("Withdraw successful. New balance:", self.__balance)
    def display_time(self):
        today = datetime.datetime.now()
        print("date:", today)

    def display_date(self):
        date = datetime.date.today()
        print("today:" , date)   
     
    @classmethod

    def display_bank(cls):
        print("bank name :", cls.bank_name)


    def __add__(self, other):
        return self.__balance + other.__balance

b1 = Account("Yash",  10000)
b2 = Account("Rahul", 15000)
b1.display()
b2.display()

print("\nYash old balance :" ,  b1.get_balance())
b1.display_time()
b1.display_date()
print("Rahul old balance : " , b2.get_balance())
b2.display_time()
b2.display_date()

print(" \n**************")
b1.set_balance(12000)
b2.set_balance(18000) 


print("\n_____Updated Balance_____")
print("\nYash new balance :" ,b1.get_balance())
print("Rahul new Balance :" , b2.get_balance())
b1.deposit(5000)
b2.deposit(10000)
print("\n_____Updated Balance After Deposit_____")

print("\nYash new balance after deposit:" ,b1.get_balance())
print("Rahul new Balance after deposit:" , b2.get_balance())

# b1.withdraw(1000)
# b2.withdraw(4000)
# print("\nYash balance after withdraw:" , b1.get_balance())
# print("Rahul balance after withdraw:" , b2.get_balance())
print("\n_____Updated Balance After Withdraw_____") 
try:
    b1.withdraw(10)

except ValueError as e:
    print("\nYash Situation Error:", e)

try:
    b2.withdraw(200)

except ValueError as e:
    print("Rahul Situation Error:", e)


try:
    a =10
    b = int(input("Enter no for div: "))
    print(a/b)
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")



try:  
    amount =int(input ("Enter amount to withdraw: "))  #dont want show massage 
    print("Amount entered:", amount)
except ValueError:
    print("Error: Invalid input. Please enter a valid integer amount.")

try:
    # balance = int(input("enter balance:"))
    print("balance:", balance)
except NameError:
    print("Error: 'balance' variable is not defined.")    


print("\n_____Container Class_____")

bank = Bank()

bank.add_account(b1)
bank.add_account(b2)

bank.display_account()
Account.display_bank()

total = b1 + b2
print("total balance = :" , total)

async def task1():
    print("Task 1 Started")
    await asyncio.sleep(2)
    print("Task 1 completed")

async def task2():
    print("Task 2 started")
    await asyncio.sleep(2)
    print("task 2 completed")   

async def main():
    await asyncio.gather(task1(),task2())

asyncio.run(main())



def task1():
    print("Task 1")
    time.sleep(2)

def task2():
    print("Task 2")
    time.sleep(2)

t1 = threading.Thread(target=task1)
t2 = threading.Thread(target=task2)

t1.start()
t2.start()

t1.join()
t2.join()
