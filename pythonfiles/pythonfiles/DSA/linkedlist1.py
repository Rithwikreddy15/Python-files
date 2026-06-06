class Node():
    def __init__(self,data):
        self.data=data
        self.next=None
        
class linkedlist:
    def __init__(self):
        self.head=None
        self.size=0
        
    
        
    def insert(self,data):
        node=Node(data)
        if self.head is None:
            self.head=node
        else:
            current=self.head
            while current.next:
                current=current.next 
            current.next=node

list=linkedlist()
list.insert("python")
list.insert("programming")
list.insert("is")
list.insert("easy")

current=list.head
while current:
    print(current.data)
    current=current.next 
    