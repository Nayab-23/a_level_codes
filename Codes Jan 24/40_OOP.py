class Book:
    def __init__(self, author, title):
        self.myAuthor = author
        self.myTitle = title
    
    def displayDetails(self):
        print(f"The book {self.myTitle} was written by {self.myAuthor}.")
        
        
class Ebook(Book):
    def __init__(self, author, title, narrator):
        super().__init__(author, title)
        self.myNarrator = narrator
        
    def displayEbookDetails(self):
        super().displayDetails()
        # The real use of super() is to BUILD UPON the parent class' methods
        print(f"My favourite Audiobook of it is read by {self.myNarrator}.")
        
        
LOTR = Ebook("Tolkien","Lord Of The Rings", "Robert Inglis")
LOTR.displayEbookDetails()    