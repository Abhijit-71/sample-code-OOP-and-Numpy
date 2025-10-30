#regular class

class Student:
    def __init__(self , name , stand , gender):
        self.name = name
        self.stand = stand
        self.gender = gender

    def intro(self):
        return f"{self.name} is a {self.gender} studying in class {self.stand}"



'''abhijit = Student("Abhijit","12","male")
print(abhijit.intro())

lewis = Student("Lewis","full","male")
print(abhijit.name)
print(lewis.intro())'''


#class by inheritance
class StudentFit(Student):
    def __init__(self , name , stand , gender , height , weight):
        super().__init__(name , stand , gender)
        self.height = height
        self.weight = weight


aman = StudentFit("Aman","12","male","189cm","67kg")
print(aman.name)
print(aman.height)
print(aman.gender)
print(aman.intro())

#encapsulation class 
