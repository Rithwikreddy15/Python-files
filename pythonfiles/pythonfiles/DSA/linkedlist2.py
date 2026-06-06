class Node:
    def _init_(self, data):
        self.data=data
        self.next=None
 
# class SingleLinkedList:
#     def _init_(self):
#         self.head=None
#         self.size=0
       
#     def insert(self, data):
#         node=Node(data)
#         if self.head is None:
#             self.head=node
#         else:
#             current=self.head
#             while current.next:
#                 current=current.next
#             current.next=node
 
#using tail node
class SingleLinkedList:
    def _init_(self):
        self.head=None
        self.tail=None
        self.size=0
       
    def insert(self, data):
        node=Node(data)
        if self.tail:
            self.tail.next=node
            self.tail=node
        else:
            self.head=node
            self.tail=node
 
 
list=SingleLinkedList()
list.insert("Python")
list.insert("Programming")
list.insert("is")
list.insert("easy")
 
#traverse
current=list.head
while current:
    print(current.data)
    current=current.next
 
 
class Node:
    def _init_(self, data):
        self.data=data
        self.next=None
 
# class SingleLinkedList:
#     def _init_(self):
#         self.head=None
#         self.size=0
       
#     def insert(self, data):
#         node=Node(data)
#         if self.head is None:
#             self.head=node
#         else:
#             current=self.head
#             while current.next:
#                 current=current.next
#             current.next=node
 
#using tail node
class SingleLinkedList:
    def _init_(self):
        self.head=None
        self.tail=None
        self.size=0
       
    def insert(self, data):
        node=Node(data)
        if self.tail:
            self.tail.next=node
            self.tail=node
        else:
            self.head=node
            self.tail=node
 
 
list=SingleLinkedList()
list.insert("Python")
list.insert("Programming")
list.insert("is")
list.insert("easy")
 
#traverse
current=list.head
while current:
    print(current.data)
    current=current.next
    