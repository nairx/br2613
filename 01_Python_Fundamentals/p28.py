class Employee:
    def __init__(self,name):
        self.__name = name 
    def getName(self):
        print(self.__name)
    def setName(self,name):
        self.__name = name

e = Employee("John")
e.getName()
e.setName("Amy")
e.getName()