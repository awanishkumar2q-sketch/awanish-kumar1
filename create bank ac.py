from pathlib import Path
import json
import random
import string
class Bank:
    database ='database.json'
    data = []

    try:
        if Path(database).exists():
            with open(database) as fs:
                data = json.loads(fs.read())
        else:
            print("sorry we are facing some issues")

    except Exception as err:
        print(F"An error occured as {err}")

    @classmethod
    def __update(cls):
        with open(cls.database,'w') as fs:
            fs.write(json.dumps(cls.data))

    @staticmethod
    def __accountno():
        alpha = random.choices(string.ascii_letters,k = 5)
        digits = random.choices(string.digits, k = 4)
        id = alpha + digits
        random.shuffle(id)
        return "".join(id)  # list to convert string use of .join method
    
    
    def createaccount(self):
        d = {
            "name" : input("Please tell your name: "),
            "email": input("Please tell your mail:"),
            "phone No.": int(input("Tell your phone number")),
            "pin":int(input("Please tell your pin(4 digit)")),
            "Account No.": Bank.__accountno()
        }
        print(f"please note down your account number : {d['Account No.']}")
        if len(str(d['pin']))!= 4:
            print("please review your pin ")
        
        elif len(str(d["phone No."])) != 10:
            print("please review your phone number")
        else:
            Bank.data.append(d)
            Bank.__update()

    def deposite_money(Self):
        accNo = input("Tell your account  number:- ")
        pin = input("Tell your pin: ")
        user_data = [i for i in Bank.data if i['Account no.']==accNo and i [pin]==pin]
        print(user)
        if not user_data:
            print("user not found")
        else:
            amount = int(input("enter amount to be deposited"))
            if amount <=0:
                print("invalid amount")
            elif amount > 1000:
                print("greter than 10000")
            else:
                user_data[0]['balance']+=amount
                Bank.__update()
                print("amount created")

    def withdraw_money(Self):
        accNo = input("Tell your account  number:- ")
        pin = input("Tell your pin: ")
        user_data = [i for i in Bank.data if i['Account no.']==accNo and i [pin]==pin]
        print(user)
        if not user_data:
            print("user not found")
        else:
            amount = int(input("enter amount to be withdraw:"))
            if amount <=0:
                print("invalid amount")
            elif amount > 1000:
                print("greter than 10000")
            else:
                if user_data[0]['balance']<amount:
                    print("insufficent balance")
                else:
                    user_data[0]['balance'] 
                print("amount debited")

user = Bank()
print("press 1 for creating an account")
print("press 2  to deposit money ")
print("press 3 to withdraw money")
print("press 4 for details")
print("press 5 for updating the details")
print("press 6 for deleting the account")


check = int(input("Tell your choice : -"))

if check == 1:
    user.createaccount()

if check == 2:
    user.deposite_money()