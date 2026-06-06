class Node:
    def __init__(self,data):
        self.data=data
        self.left_child=None
        self.right_child=None
        
node1=Node("root node")
node2=Node("Left subtree")
node3=Node("Right subtree")

node1.right_child=node3
node1.left_child=node2

def traverse(root):
    current=root
    if current is None:
        return
    else:
        print(current.data)
        traverse(current.left_child)
        traverse(current.right_child)
        
traverse(node1)