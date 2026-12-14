class Points():
    def __init__(self, x = 0, y = 1):
        self.x = x
        self.y = y

    def __str__(self):
        return("{0} and {1} is the coordinates for x and y".format(self.x, self.y))
        

p1 = Points(3,4)
print(p1)
        
