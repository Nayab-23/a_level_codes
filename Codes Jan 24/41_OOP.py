'''
A Car is made up of:
    Engine
        A car can have variable types of engines
        the engines can be in variable settings
    Lights
    
We observe that a lot of times, multiple objects come togather to create another object
'''

class Engine:
    def __init__(self, cc):
        self.mycc = cc
    
    def start(self):
        print(f"Starting your {self.mycc} engine")
        
    def sportsMode(self):
        print("Going into Sports Mode...")
        
class Lights:
    def __init__(self, wattage):
        self.wattage = wattage
        
    def turnOn(self):
        print(f"Starting your {self.wattage} Watts Lights...")
    
    def highBeam(self):
        print(f"going to high beam")
        
        
class Car:
    def __init__(self, engineCap, lightWattage, myModel):
        self.myEngine = Engine(engineCap)
        self.lights = Lights(lightWattage)
        self.model = myModel
        
    def startCar(self):
        self.myEngine.start()
        self.lights.turnOn()
        
    def RaceMode(self):
        self.myEngine.sportsMode()
        self.lights.highBeam()
        
        
        
car1 = Car(2500, 17, "Vigo")
car1.startCar()
print("Time to Race")
car1.RaceMode()