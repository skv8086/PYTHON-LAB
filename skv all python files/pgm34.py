class Rectangle:
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def __lt__(self, other):
        return (self.length * self.width) < (other.length * other.width)


# Getting input from the user
l1 = float(input("Enter length of Rectangle 1: "))
w1 = float(input("Enter width of Rectangle 1: "))

l2 = float(input("Enter length of Rectangle 2: "))
w2 = float(input("Enter width of Rectangle 2: "))

# Creating objects
r1 = Rectangle(l1, w1)
r2 = Rectangle(l2, w2)

# Comparing rectangles
if r1 < r2:
    print("Rectangle 1 has smaller area")

elif r2 < r1:
    print("Rectangle 2 has smaller area")

else:
    print("Both rectangles have equal area")