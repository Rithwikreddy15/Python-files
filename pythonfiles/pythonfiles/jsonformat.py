# import json as js
# book_json='{"title":"physics","price":1.2}'
# book_python=js.loads(book_json)
# print(book_python)
# print(book_python['title'])
# print(book_python['price'])


import json as js
class Book:
    def __init__(self,title,author,price):
        self.title=title
        self.author=author
        self.price=price
        
    def showdetails():
        print(self.title,self.author,self.price)
        
book=Book("python","rossum",1.4)
book_json=js.dumps(book.__dict__)
print(book_json)