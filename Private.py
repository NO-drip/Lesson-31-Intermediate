class myClass:

    __privateVar = 27;
    def __privmeth(self):
        print("I am inside my class.")

    def hello(self):
        print("The value of private variable is :", myClass.__privateVar)

foo = myClass()
foo.hello()
foo.__privmeth()
    

