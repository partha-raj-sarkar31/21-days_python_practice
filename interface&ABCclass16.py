from abc import ABC,abstractmethod
class Account(ABC):
    def __init__(self,accNo,accName,balance):
        self.accNo=accNo
        self._accName=accName#acess- subclass
        self.__balance=balance#getter,setter
        
        #method
    def show_accNo(self):
        return self.accNo
       
        
        
    def show_accBalance(self): #getter method
        return self._Account__balance
     
     #setter method   
    def updateBalance(self,newAmount):
        if newAmount > 0:
            self.__balance += newAmount
            print(f"{newAmount} tk Deposit successful")
        else:
            print("Invalid deposit")
            
    @abstractmethod
    def withdraw (self,newAmount):
        pass
        
class SavingAccount(Account):
    def withdraw(self,newAmount):
        newAmount= int(newAmount)
        if newAmount <= self.show_accBalance( ):
            self._Account__balance -= newAmount
            
            print(f"{newAmount} tk Withdraw successful from SavingA")
        else:
            print("balance insuffecient")
        
class CurrentAccount(Account):
    def withdraw(self,newAmount):
        newAmount= int(newAmount)
        if newAmount <= self.show_accBalance( ) + 500 :
            self._Account__balance -= newAmount
            
            print(f"{newAmount} tk withdraw from CurrentA")
        else:
            print("Overdraft limit exxed")
                
s1=SavingAccount(101,"Partha",10000)
c1=CurrentAccount(102,"raj",15000)
     
s1.withdraw(500)
print("Remaining balance:", s1.show_accBalance())

c1.withdraw(15400)
print("Remaining balance:", c1.show_accBalance())
            
        