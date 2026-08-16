class simpleclass:
    atribute1 = 10
    atribute2 = 20
obj1 = simpleclass
obj2 = simpleclass

print(obj1.atribute1)

#### change objet value
obj1.atribute1 = 100
print(obj1.atribute1)

### to change inside the class
simpleclass.atribute1 = 200
print(obj1.atribute1)


class methodclass:
    def venkyfunction(self):
        print("this is method in the class")

object1 = methodclass()
object1.venkyfunction()

##### __init__() methos

class contructor:
    def __init__(self):
        print("this init method called automatically when class is called")
var1 = contructor()

##### example init method

class Bankaccount:
    def __init__(self, accountno, accountname, ifsecode, balance):
        self.accountno = accountno
        self.accountname = accountname
        self.ifsecode = ifsecode
        self.balance = balance
    def display(self):
        print(self.accountno, self.accountname, self.ifsecode, self.balance)
bankobj = Bankaccount(123456, "venky", "e2124", 2345)

bankobj.display()


######### 3 methods

class Bankaccount:
    def __init__(self, accountno, accountname, ifsecode, balance):
        self.accountno = accountno
        self.accountname = accountname
        self.ifsecode = ifsecode
        self.balance = balance
    def withdraw(self, amount):
        self.balance -= amount
    def deposit(self, amount):
        self.balance += amount
    def checkbalance(self):
        print(self.balance)
bankobj = Bankaccount(123456, "venky", "e2124", 10000)

bankobj.checkbalance()
bankobj.deposit(5000)
bankobj.checkbalance()

############### Inheritence

#### single inheritence

 ## syntax class childclassname(parentclassname)

class parent:
    def method1(self):
        print("this is parent class")

class child(parent):
    def method2(self):
        print("this is child" )

child1 = child()
child1.method2() ### calling child class
child1.method1()  ### calling parent class method from child class


#### removing the duplicate code is another objective of the python inheritence
