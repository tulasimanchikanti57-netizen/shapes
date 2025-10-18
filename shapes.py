class Shape:
    def no_of_sides(self):
        print("This Shape has many sides")

class Square(Shape):
    def no_of_sides(self):
        print("A square has 4 sides")
s1=Shape()
s2=Shape()
s1.no_of_sides()
s2.no_of_sides()
