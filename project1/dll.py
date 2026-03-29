class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None
class dll:
    def __init__(self):
        self.head = None
    def at_begin(self, data):
        node = Node(data)
        if self.head is None:
            self.head = node
            return
        node.next = self.head
        self.head.prev = node
        self.head=node
    def display(self):
        current = self.head
        while current is not None:
            print(current.data,end="<->")
            current = current.next
        print("None")
    def at_end(self, data):
        newnode = Node(data)

        if self.head is None:
            self.head = newnode
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = newnode
        newnode.prev = current
    def at_position(self,data,position):
        newnode = Node(data)
        if position == 0:
            self.head = newnode
            return
        current = self.head
        count = 0
        while current is not None and count < position-1 :
            current = current.next
            count += 1
        newnode.next=current.next
        current.next.prev=newnode
        newnode.prev = current
        current.next = newnode
    def display_reverse(self):
        if self.head is None:
            print("None")
            return
        current = self.head
        while current.next:
            current = current.next
        while current:
            print(current.data,end="<->")
            current = current.prev
        print("None")
    def d_at_begin(self):
        if self.head is None:
            print("List is empty")
        self.head = self.head.next
        self.head.prev = None
    def d_at_end(self):
        if self.head is None:
            print("List is empty")
        current = self.head
        while current.next:
            current = current.next
        current.prev.next = None
    def d_at_position(self,position):
        if self.head is None:
            print("List is empty")
        if position == 0:
            self.head = self.head.next
            self.head.prev = None
        current = self.head
        count = 0
        while current is not None and count < position-1:
            current = current.next
            count += 1
        if current.prev:
            current.prev.next = current.next
        if current.next:
            current.next.prev = current.prev


s=dll()
s.at_end(35)
s.at_begin(30)
s.at_begin(20)
s.at_begin(10)
s.at_end(40)
s.display()
s.at_position(0,4)
s.display()
s.display_reverse()
s.d_at_begin()
s.d_at_end()
s.display()
s.at_begin(10)
s.display()
s.d_at_position(4)
s.display()