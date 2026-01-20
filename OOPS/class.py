# class Person:
#     name  = "unknown"

# p1 = Person()
# p2 = Person()

# print(p1.name)
# print(p2.name)

class Person:
    def __init__(self,name,age):
        self.name = name
        self.age = age

# p1 = Person("swalih","age")
# print(p1)

class student:
    school = "ABCHSS"

    def __init__(self,name,marks):
        self.name = name
        self.marks = marks
    
    def display(self):
        print(self.name,self.marks)
    
    @classmethod
    def change_school(cls,new_school):
        cls.school = new_school
    
    @staticmethod
    def is_pass(marks):
        return marks >= 40
    
#usage
s1 = student("naseem",50)
s2 = student("ali",40)
s3 = student("denis",70)