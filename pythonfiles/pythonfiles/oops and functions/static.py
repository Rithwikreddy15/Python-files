class Book:
    count=0
    def __init__(self,title,author,price,publicationdate):
        self.title=title
        self.author=author
        self.price=price
        self.publicationdate=publicationdate
        Book.count+=1
        
    def displaydetails(self):
        print(f"title:{self.title}")
        print(f"author:{self.author}")
        print(f"price:{self.price}")
        print(f"publicationdate:{self.publicationdate}")
        
    @staticmethod
    def getcount():
        print(f"total books created: {Book.count}")
        
book1=Book("sunny","Reddy",9999,"12-11-2003")
book1.displaydetails()
Book.getcount()