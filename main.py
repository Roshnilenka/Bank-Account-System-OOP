from abc import ABC, abstractmethod

class TransactionHistory:

    def __init__(self):
        self.transactions = []

    def log(self, message):
        self.transactions.append(message)

    def show_history(self):
        print("\nTransaction History:")

        for transaction in self.transactions:
            print(transaction)


class Account(ABC):

    def __init__(self, owner, balance=0):
        self.owner = owner
        self._balance = balance
        self.history = TransactionHistory()

    def _validate_amount(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero")

    
    def deposit(self, amount):

        self._validate_amount(amount)

        self._balance += amount

        print("Rs.", amount, "deposited in your bank account")

        self.history.log(f"Deposited Rs. {amount}")

    
    @abstractmethod
    def withdraw(self, amount):
        pass

   
    @property
    def balance(self):
        return self._balance

    
    
    def apply_interest(self):
        pass


class SavingsAccount(Account):

    def __init__(self, owner, balance=0, interest_rate=0.03):

        super().__init__(owner, balance)

        self.interest_rate = interest_rate

    
    
    def withdraw(self, amount):

        self._validate_amount(amount)

        if amount > self._balance:
            raise ValueError("Insufficient balance in your account")

        self._balance -= amount

        print("Rs.", amount,"withdrawn from your savings account")

        self.history.log(f"Withdrawn Rs. {amount} from SavingsAccount")

    
    def apply_interest(self):

        interest = self._balance * self.interest_rate

        self._balance += interest

        print("Interest added to savings account: Rs.",interest)

        self.history.log(f"Interest added: Rs. {interest}")



class CurrentAccount(Account):

    def __init__(self, owner, balance=0, overdraft_limit=5000):

        super().__init__(owner, balance)

        self.overdraft_limit = overdraft_limit

  
    def withdraw(self, amount):

        self._validate_amount(amount)

        minimum_balance = -self.overdraft_limit

        if self._balance - amount < minimum_balance:

            raise ValueError("Withdrawal exceeds overdraft limit")

        self._balance -= amount

        print("Rs.", amount,"withdrawn from your current account")

        self.history.log( f"Withdrawn Rs. {amount} from CurrentAccount")

    def apply_interest(self):

        print("No interest applied to current account")

        self.history.log("No interest applied to CurrentAccount")


def process_month_end(accounts):

    for acc in accounts:

        acc.apply_interest()



class JointAccount:

    def __init__(self,owner1,owner2,balance=0,threshold=10000):

        self.owner1 = owner1
        self.owner2 = owner2

        self._balance = balance

        self.threshold = threshold

        self.history = TransactionHistory()

        self.approvals = set()

    
    
    @property
    def balance(self):
        return self._balance

    
    def deposit(self, amount):

        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero")

        self._balance += amount

        print("Rs.", amount,"deposited into joint account")

        self.history.log(f"Deposited Rs. {amount}")

    

    def approve_withdrawal(self, owner, amount):

        if owner not in (self.owner1, self.owner2):
            raise ValueError("Only joint account owners can approve withdrawal")

        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero")

        if amount > self._balance:
            raise ValueError("Insufficient balance in joint account")

        if amount <= self.threshold:

            self._balance -= amount

            print("Rs.", amount,"withdrawn from joint account")

            self.history.log(f"Withdrawn Rs. {amount}")

            return

        self.approvals.add(owner)

        print(owner,"approved withdrawal of Rs.",amount)

        if self.owner1 in self.approvals and self.owner2 in self.approvals:

            self._balance -= amount

            print("Both owners approved.")

            print("Rs.", amount,"withdrawn from joint account")

            self.history.log(f"Joint withdrawal approved and completed: Rs. {amount}")

            self.approvals.clear()

        else:

            print("Waiting for approval from the other owner.")



print("\n SAVINGS ACCOUNT ")

savings = SavingsAccount("Roshni",10000, 0.03)

print("Owner:", savings.owner)
print("Initial balance:", savings.balance)

savings.deposit(5000)

savings.withdraw(2000)

print("Final savings balance:",savings.balance)

print("\n CURRENT ACCOUNT ")

current = CurrentAccount("Roshni",5000,5000)

print("Owner:", current.owner)
print("Initial balance:", current.balance)

current.deposit(2000)

current.withdraw(10000)

print("Final current balance:",current.balance)



print("\n MONTH END PROCESSING ")

accounts = [savings, current]

process_month_end(accounts)

print("Savings balance after interest:", savings.balance)

print("Current balance after month end:", current.balance)



print("\n SAVINGS HISTORY ")

savings.history.show_history()


print("\n CURRENT ACCOUNT HISTORY")

current.history.show_history()




print("\n JOINT ACCOUNT ")

joint = JointAccount("Roshni","Rahul",30000,10000)

print("Joint account owners:", joint.owner1, "and", joint.owner2)

print("Initial joint balance:",joint.balance)


print("\nWithdrawal below threshold:")

joint.approve_withdrawal("Roshni",5000)

print("Joint balance:", joint.balance)


print("\nWithdrawal above threshold:")

joint.approve_withdrawal("Roshni",15000)

print("Joint balance:",joint.balance)



joint.approve_withdrawal("Rahul",15000)

print("Joint balance:",joint.balance)



print("\nJOINT ACCOUNT HISTORY")

joint.history.show_history()

