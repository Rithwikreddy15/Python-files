class Book:
    title=None
    def read(self, title):
        self.title=title
        print(f"Reading a book :{title}")
book=Book()
book.read("python programming")

class Book:
  
    title = None
    author = None
    price = 0
    
    def initdetails(self, title, author, price):
    
        self.title = title
        self.author = author
        self.price = price
        
    def showDetails(self):
      
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Price: {self.price}")


my_book = Book()
my_book.initdetails("Python Programming", "Guido van Rossum", 500)
my_book.showDetails()
       
     
    
        
        
    