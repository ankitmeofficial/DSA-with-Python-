# encapsulation 
# inside the atm machine you can deposite and view the balance but can not see the how it work inside the atm 
# make a varibale which is private variable 
# to make a privae varibale we use .__   just before the varialbe and after self word

class Bank:
    def __init__(self , amount):
        self.__amount=amount

    def deposite(self,addmoney):
        self.__amount+=addmoney
        print("money got deposited successfully ")

    def checkamount(self):
        print("your balance is ", self.__amount)

chunu=Bank(1000)
chunu.checkamount()
chunu.deposite(2000)
chunu.checkamount()


        