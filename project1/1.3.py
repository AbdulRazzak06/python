class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
class ll:
    def __init__(self):
        self.head = None
    def display(self):  
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")
l=ll
a=Node(0)
b=Node(1)
a.next =b
b.next = Node(2)
l.head = a
l.display()





