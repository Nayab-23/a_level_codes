'''
Make a class called treasure chest
Attributes:
    Question : string
    Answer : integer
    Points : integer
    PlayerName : string
The first three attributes need to be kept private

-Getter for Question
-Function that checks if the answer is correct or not
-Implement a method for points where 
correct ans in first attempt is full points
correct ans in 2 attempts is half points
correct answer in 3/4 attempts is 1/4 points
wrna you get a zero

'''

class Chest:
    # PRIVATE Question : string
    # PRIVATE Answer : integer
    # PRIVATE Points : integer
    def __init__(self, Question, Answer, Points, Name):
        self.__Question = Question
        self.__Answer = Answer
        self.__Points = Points
        self.PlayerName = Name
        
    def getQuestion(self):
        return self.__Question
    
    def checkAns(self, usrAns):
        if usrAns == self.__Answer:
            return True
        else:
            return False
        
    def pointCalc(self, attempts):
        if attempts == 1:
            return self.__Points
        elif attempts == 2:
            return (self.__Points//2)
        elif attempts == 3 or attempts == 4:
            return (self.__Points//4)
        else:
            return 0
        

Q1 = Chest("Who is the best CS instructor?", "KGM", 100000000000, "Zoha")

# How do I print the Question

# print(Q1.getQuestion())

print(Q1.PlayerName)

for i in range(10):
    print(Q1.getQuestion())
    usr_ans = input("Please answer the Question above: ")
    if Q1.checkAns():
        points = Q1.pointCalc(i)
        print(f"Your points are {points}")