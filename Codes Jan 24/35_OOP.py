'''
Encapsulation
Encapsulation allows you to hide the internal state of an object from the outside world
This means that the Object's data can only be accessed or modified through it's methods.
This prevents external etities, from damaging the object


-hiding the class attribute from code oustide the class
        these attributes are accessible only from within the class    
'''


class YTchannel:
    # PRIVATE Subscriber : INTEGER
    def __init__(self, Name, VidCount, SubCount):
        self.Name = Name
        self.VidCount = VidCount
        self.__Subscribers = SubCount
    
    def setSubscribers(self, count):
        self.__Subscribers = count
    
    def getSubscribers(self):
        return self.__Subscribers
        
ch1 = YTchannel("Zainematics", "808", 98199)
print(ch1.Name)

# print(ch1.Subscribers)
# ch1.Subscribers = 100000
# print(ch1.Subscribers)

"Does this mean that there is no way to access private variables?"
# Enter Setters/Getters

ch1.setSubscribers(100000)
print(ch1.getSubscribers())
