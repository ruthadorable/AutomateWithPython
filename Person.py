class Person:
    def __init__ (self):
        self.firstname="John"
        self.lastname="Doe"
        self.age=27

    def __init__(self,firstname, lastname,age):
        self.firstname=firstname
        self.lastname=lastname
        self.age=age

    def greet(self):
        return f"Hello {self.firstname}"

fname=input("Whats your firstname?")
lname= input("Whats your last name?")
age= input("How old are you?")
person= Person(fname,lname,age)

print(person.greet())
person2=Person
print(person2.greet(Person()))