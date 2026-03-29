class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
class LinkedList:
    def __init__(self):
        self.head = None
    def __str__(self):
        return str(self.value)

    def insert(self, value):
        node=Node(value)
        if self.head is None:
            self.head = node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = node
    def remove(self, value):
        if self.head is None:
            print("List is empty")
            return
        if self.head.value == value:
            self.head = self.head.next
            return
        current = self.head
        while current.next and current.next.value!= value:
            current = current.next
        if current.next is None:
            print("Value not found")
            return
        current.next = current.next.next
    def display(self):
        current = self.head
        while current:
            print(current.value, end=" -> ")
            current = current.next
        print("None")
    def reverse(self):
        current = self.head
        prev = None
        while current:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node
        self.head = prev
    def beginning(self, value):
        node = Node(value)
        node.next = self.head
        self.head = node
    def at_position(self, value, position):
        node = Node(value)
        if position == 0:
            self.beginning(value)
            return
        current = self.head
        count = 0
        while current is not None and count < position - 1:
            current = current.next
            count += 1
        if current is None:
            print("Invalid position")
            return
        node.next = current.next
        current.next = node
    def at_end(self, value):
        self.insert(value)
        return
        current = self.head
        while current.next:
            current = current.next
        current.next = node
    def delete_at_end(self):
        if self.head is None:
            print("List is empty")
            return
        current = self.head
        while current.next and current.next.next:
            current = current.next
        if current.next is None:
            print("List has only one element")
            return
        current.next = None
    def delete_at_begin(self):
        if self.head is None:
            print("List is empty")
            return
        self.head = self.head.next  
    def middle(self):
        if self.head is None:
            print("List is empty")
            return
        slow = self.head
        fast = self.head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        print("Middle element:", slow.value)
        
    def delete_position(self, position):
        if self.head is None:
            print("List is empty")
            return
        if position == 0:
            self.head = self.head.next
            return
        count = 0
        prev = None
        current = self.head
        while current is not None and count < position:
            prev = current
            current = current.next
            count += 1
        if prev is None or current is None:
            print("Invalid position")
            return
        prev.next = current.next
        current = None
s=LinkedList()
s.display()
s.insert('a')
s.insert(10)
s.insert(20)
s.insert(30)
s.display()
s.remove(20)
s.display()
s.reverse()
s.insert(40)
s.display()
s.beginning(5)
s.display()
s.at_position(15, 2)
s.display()
s.at_end(50)
s.display()
s.delete_at_end()
s.display()
s.delete_at_begin()
s.display()
s.remove(40)
s.delete_at_begin()
s.delete_at_begin()
s.delete_at_begin()
# s.delete_at_begin()
s.middle()
