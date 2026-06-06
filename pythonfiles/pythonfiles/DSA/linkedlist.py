class node():
    def __init__(self,data):
        self.data=data
        self.next=None
        
            
# n1=node(100)
# n2=node(200)
# n3=node(300)


# n1.next=n2
# n2.next=n3

# print(n1.data,n1.next)
# print(n2.data,n2.next)
# print(n3.data,n3.next)

nodes=(node(100),node(200),node(300))
nodes[0].next=nodes[1]
nodes[1].next=nodes[2]

#traverse

current=nodes[0]
while current:
    print(current.data)
    current=current.next