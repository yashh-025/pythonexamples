
class Bank:
    def __init__(self, name, account_no):
        self.name = name
        self.account_no = account_no

    def display(self):
        print("Name:", self.name)
        print("Account No:", self.account_no)


b1 = Bank("Yash", 101)
b2 = Bank("Rahul", 102)

b1.display()
b2.display()






