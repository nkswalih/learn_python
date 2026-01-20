
#public all can access
class User:
    def __init__(self,name):
        self.name = name
#access
u = User("Swalih")
print(u.name)

#private

class User2:
    def __init__(self,age):
        self._age = age

#access
class Admin:
    def show_age(self):
        print(self._age)

#protected
class User3:
    def __init__(self,password):
        self.__password = password

p = User3("12334")
print(p._User3__password) #name mangling