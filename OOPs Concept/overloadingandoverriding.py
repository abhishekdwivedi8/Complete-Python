class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    # Method to overload the + operator
    def __add__(self, p):
        return Point(self.x + p.x, self.y + p.y)

    # Method to overload the - operator
    def __sub__(self, p):
        return Point(self.x - p.x, self.y - p.y)
    
    def sum(self, p):
        return Point(self.x + p.x, self.y + p.y)

    # Method to display the point
    def display(self):
        print(f"Point({self.x}, {self.y})")

p1 = Point(2, 3)
p2 = Point(5, 7)
p5 = p1.sum(p2)  # Using normal method to add two points
p5.display()  # Output: Point(7, 10)
p3 = p1 + p2  # We overloaded the + operator by writing __add__ method
p4 = p1 - p2

p = p1 + p2  # Using overloaded + operator
p.display()  # Output: Point(7, 10)
p3.display()  # Output: Point(7, 10)
p4.display()  # Output: Point(-3, -4)