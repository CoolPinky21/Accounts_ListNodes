#Part 1
class BankAccount:
    def __init__(self, name, balance):
        #account balance
        self.balance= balance
        #account holder
        self.name = name

    def deposit(self,amount:float):
        #can only deposit a positve amount
        if amount > 0:
            self.balance += amount
            #directions said to use float so
            self.balance = float(self.balance)
            #money has no more than 2 decimal places
            self.balance = round(self.balance,2)
    
    def withdraw(self, amount:float):
        #can only withdraw if the amount is not greater than balance
        #amount is being subtracted from balance so input must be positve
        if (amount <= self.balance) and (amount > 0):
            self.balance -= amount
            #directions said to use float so
            self.balance = float(self.balance)
            #money can only have at most 2 decimal places
            self.balance = round(self.balance,2)
    
    def get_balance(self):
        #returning balance
        #directions said to use float()
        return float(self.balance)
    
    def __str__(self):
        return f"Name: {self.name}\nBalance: {self.balance}"
    
    __repr__ = __str__

class SavingsAccount(BankAccount):
    def __init__(self, name, balance):
        super().__init__(name,balance)
        #3% interest for balances equal to or less than $1,000
        if self.balance <= 1000:
            self.interest = 0.03
        #5% interest for balances between $1,001 and $5,000
        elif self.balance <= 5001:
            self.interest = 0.05
        #7% interest for balances above $5,001
        else:
            self.interest = 0.07
    
    def apply_interest(self):
        interest = self.interest * self.balance
        #adding interest to the current balance
        self.balance += interest
        #directions said to use float so
        self.balance = float(self.balance)
        #money should be at most 2 decimal places
        self.balance = round(self.balance,2)
        #The interest rate is dynamic, meaning it changes based on the account
        #balance, so I need to update it.
        #3% interest for balances equal to or less than $1,000
        if self.balance <= 1000:
            self.interest = 0.03
        #5% interest for balances between $1,001 and $5,000.
        elif self.balance <= 5001:
            self.interest = 0.05
        #7% interest for balances above $5,001
        else:
            self.interest = 0.07
    #This was given in the starter code even if it wasn't a mentioned method
    def __str__(self):
        return f"Name: {self.name}\nBalance: {self.balance}"
    
    __repr__ = __str__
    
    
class CheckingAccount(BankAccount):
    def __init__(self,name,balance):
        super().__init__(name,balance)
    
    def withdraw(self,amount:float):
        #I can not withdraw more than 500 dollars
        #that is the limit
        check = self.balance - amount
        if check < -500:
            return
        self.balance = check
        #withdrawing with a negative balance
        #would cause an overdraft fee
        if self.balance < 0:
            self.balance -= 25
        #money can only have at most 2 decimal places
        #directions said to use float so
        self.balance = float(self.balance)
        self.balance = round(self.balance,2)


#Part 2
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def find_cycle_length(head):
    d = {}
    #head is the first node in the linked list
    current = head
    #traverse the whole list
    while current != None:
        #if value of node not is dictionary, then I never came
        #across it before
        if current.val not in d.keys():
            #start length of nodes away at 0 because
            #are currently at that node
            d[current.val] = 0
            #add one to all the nodes in the dictionary because we move on to another
            #node without a cycle
            for key in d.keys():
                d[key] += 1
        else:
            #if value is already in dictionary then it was already visited
            #value of the key is the length away from the node that started the cycle
            return d[current.val]
        current = current.next
    #went throught the list without finding a cycle
    return -1

#Part 3   
#if the smallest index is greater than the target
def findSmallestIndex(nums, target):
    #can't have a smallest index if there are None
    if len(nums) == 0:
        return -1
    elif len(nums) == 1:
        #length of 1 means it is or isn't
        #having array[index] greater than target means 0 is the smallest index
        if nums[0] > target:
            return 0
        else:
            #if the array[index] is less than target then there is no smallest
            return -1
    #sees if array[0] is greater than target
    if nums[0] > target:
        #if yes start smallest at 0
        smallest = 0
    else:
        #if no start smallest at None
        smallest = None
    for i in range(1,len(nums)):
        #if number is greater than target
        if nums[i] > target:
            #if there was no smallest index yet
            if smallest == None:
                #set smallest equal to the index
                smallest = i
        else:
            #if smaller than reset smallest to None
            smallest = None
    if smallest == None:
        #no number in the array was greater than targer
        return -1
    else:
        return smallest

def run_tests():
    pass

if __name__ == "__main__":
    run_tests()