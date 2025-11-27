class square:

    def __init__(self, side):
        self.side = side

    def area(self):
        print("My Are is :",self.side**2)

class circle:

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        print("My are is :", 3.14*self.radius*self.radius)

osquare = square(5)
ocirlce  = circle(5)

for shape in (osquare,ocirlce):
    shape.area()