capacity=5
data=[0]*(capacity)
top=-1

def push(e):
    global top
    top+=1
    data[top]=e
    
def show():
    for i in data:
        print(i)
        
def revshow():
    for i in range(top,-1,-1):
        print([data[i]])
        
        
push(100)
push(200)
push(300)
push(400)

# push(400)  stack overflow

show()
revshow()


# class Node:
#     def __init__ (self,data):
#         self.data=data
#         self.next=None
        

# class stack:
#     def __init__(self):
#         self.top=None
#         self.size=0
        
#     def push(self,data):
#         node=Node(data)
#         if self.top:
#             node.next=self.top
#             self.top=node