class Computer:

    def __init__(self):
        self.__maxprice = 900

    def sell(self):
        print("The price of this computer is {}".format(self.__maxprice))

    def setMaxprice(self, price):
        self.__maxprice = price

c = Computer()
c.sell()

c.__maxprice = 200
c.sell()

c.setMaxprice(200)
c.sell()