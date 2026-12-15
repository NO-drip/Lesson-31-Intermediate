class Account:
    def __init__(self, store_owner, pin):
        self.store_owner = store_owner
        self.__pin = pin

    def show_pin_status(self):
        print(f"Account PIN belongs to {self.store_owner}")

    def set_pin(self, new_pin):
        if len(new_pin) == 4 and new_pin.isdigit():
            self.__pin = new_pin
            print("PIN updated successfully!")
        else:
            print("Sorry! Please enter a 4 digit password!")
            

    def check_pin(self, ask_pin):
            if ask_pin == self.__pin:
                 print("Access granted!")
                 print(f"The pin is {self.__pin}")
            else:
                 print("Sorry take another guess!")
            

    def __str__(self):
        return("My account is :" + self.store_owner ) 

my_Account = Account("Jake", "8734")
print(my_Account)

my_Account.__pin = "1234"
my_Account.check_pin("1234")

my_Account.show_pin_status()

my_Account.set_pin("2468")
my_Account.check_pin("2468")





        

