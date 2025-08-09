'''
You are programming for a car manufacturer
All cars will have a brand
    All cars of that company will have different models

Tesla
S, 
3,
X, 
Y

Brand = Tesla
Usr_Agreement = XYOIDISDHI
Model = S

Brand = Tesla
Usr_Agreement = XYOIDISDHI
MOdel = 3

Brand = Tesla
Usr_Agreement = XYOIDISDHI
Model = X

Brand = Tesla
Usr_Agreement = XYOIDISDHI
Model = Y


We notice that there are a lot of repetitive things in every class
As a programmer, I OFC don't like that


We notice there is a relationship here
    All the classes contain the same properties of Tesla - The company
    
A sort of Parent-Child Relation between the Company and models of it
-We INHERIT from our parents
'''

class Vehicle:
    def __init__(self, carBrand):
        self.brand = carBrand
        
    def displayBrand(self):
        print(f"This car was made by {self.brand}")
    
# The following signifies that the class Car inherits from the class Vehicle    
class Car(Vehicle):
    def __init__(self,carModel, carBrand):
        super().__init__(carBrand)
        # Anything below this comment is a part of the Car class
        self.model = carModel
        
my_car = Car("X", "Tesla")
# print(my_car.model)
my_car.displayBrand()
# The function of the parent can be accessed by an object of the child class